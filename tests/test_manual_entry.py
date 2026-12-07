from decimal import Decimal

from core.models import Activity
from development.models import JournalEntry
from metrics.models import ActivityMetric, MetricCorrection
from shared.enums import ActivityType


def _activity_post(**metrics):
    data = {"date": "2026-12-03", "activity_type": ActivityType.TEAM_TRAINING,
            "duration_min": "95", "rpe_label": "Hard", "sub_type": "Technical Training"}
    data.update(metrics)
    return data


def test_parent_creates_activity_with_czech_decimals(parent_client):
    response = parent_client.post("/aktivity/nova/", _activity_post(
        total_distance="7,1", top_speed="27,2 km/h", ball_touches="1 012", touch_pct_left="38 %"))
    activity = Activity.objects.get(date="2026-12-03")
    assert response.status_code == 302
    assert activity.rpe_cr10 == 5
    m = {x.metric_id: x for x in activity.metrics.all()}
    assert m["total_distance"].value_num == Decimal("7.1") and m["total_distance"].value_raw == "7,1"
    assert m["total_distance"].unit_raw == "km"
    assert m["ball_touches"].value_num == 1012
    assert not MetricCorrection.objects.filter(activity=activity).exists()


def test_wrong_unit_is_rejected(parent_client):
    response = parent_client.post("/aktivity/nova/", _activity_post(total_distance="7100 m"))
    assert response.status_code == 200
    assert "Jednotka musí být km" in response.content.decode()
    assert not Activity.objects.filter(date="2026-12-03").exists()


def test_correction_requires_reason_and_is_audited(parent_client):
    activity = Activity.objects.get(date="2026-11-26")
    url = f"/aktivity/{activity.pk}/upravit/"
    form = parent_client.get(url).context["metric_form"]
    data = {"date": "2026-11-26", "activity_type": activity.activity_type, "duration_min": "110",
            "rpe_label": "Somewhat hard", "sub_type": "Technical Training",
            **{name: form[name].value() for name in form.fields if name != "reason"}}
    data["top_speed"] = "26,9"
    response = parent_client.post(url, data)
    assert "Uveď, proč" in response.content.decode()
    data["reason"] = "Překlep při přepisu z PDF"
    parent_client.post(url, data)
    corr = MetricCorrection.objects.get(activity=activity, metric_id="top_speed")
    assert corr.old_value_raw == "26,6 km/h" and corr.new_value_num == Decimal("26.9")
    assert corr.reason == "Překlep při přepisu z PDF" and corr.corrected_by == "rodic"
    assert ActivityMetric.objects.get(activity=activity, metric_id="top_speed").value_raw == "26,9"
    detail = parent_client.get(f"/aktivity/{activity.pk}/").content.decode()
    assert "Historie oprav" in detail and "26,6 km/h" in detail


def test_clearing_value_deletes_with_audit(parent_client):
    activity = Activity.objects.get(date="2026-11-28")
    url = f"/aktivity/{activity.pk}/upravit/"
    form = parent_client.get(url).context["metric_form"]
    data = {"date": "2026-11-28", "activity_type": activity.activity_type, "duration_min": "78",
            "contains_goalkeeping": "on", "rpe_label": "Easy",
            **{name: form[name].value() for name in form.fields if name != "reason"}}
    data["sprints"] = ""
    data["reason"] = "Hodnota patří k jiné aktivitě"
    parent_client.post(url, data)
    assert not ActivityMetric.objects.filter(activity=activity, metric_id="sprints").exists()
    assert MetricCorrection.objects.get(activity=activity, metric_id="sprints").new_value_num is None


def test_player_can_read_but_not_edit(player_client):
    activity = Activity.objects.get(date="2026-11-26")
    assert player_client.get("/aktivity/").status_code == 200
    assert player_client.get(f"/aktivity/{activity.pk}/").status_code == 200
    assert player_client.get("/aktivity/nova/").status_code == 403
    assert player_client.get(f"/aktivity/{activity.pk}/upravit/").status_code == 403


def test_player_writes_journal_entry_shown_on_timeline(player_client):
    activity = Activity.objects.get(date="2026-11-26")
    player_client.post("/denik/novy-zapis/", {
        "date": "2026-11-26", "activity": activity.pk, "text": "Zkoušel jsem víc levou."})
    entry = JournalEntry.objects.get()
    assert entry.author_role == "player" and entry.activity == activity
    html = player_client.get("/").content.decode()
    assert "Zkoušel jsem víc levou." in html
