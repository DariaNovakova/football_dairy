from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from core.access import parent_required
from core.forms import ActivityForm
from core.models import Activity
from metrics.forms import MetricValuesForm
from metrics.models import MetricCorrection
from metrics.services import apply_changes
from shared import texts
from shared.enums import MetricCategory
from shared.metric_catalog import METRICS_BY_CODE
from web.views import current_player


def activity_list(request):
    player = current_player(request)
    activities = Activity.objects.filter(player=player).prefetch_related("metrics")
    return render(request, "web/activity_list.html",
                  {"active_nav": "activities", "activities": activities})


def activity_detail(request, pk):
    activity = get_object_or_404(Activity, pk=pk, player=current_player(request))
    values = {m.metric_id: m for m in activity.metrics.all()}
    groups = []
    for category in MetricCategory:
        rows = [(spec, values[code]) for code, spec in METRICS_BY_CODE.items()
                if spec.category == category and code in values]
        if rows:
            groups.append((category.label, rows))
    corrections = MetricCorrection.objects.filter(activity=activity).select_related("metric")
    return render(request, "web/activity_detail.html", {
        "active_nav": "activities", "activity": activity, "groups": groups,
        "corrections": corrections, "journal": activity.journal_entries.all(), "texts": texts,
    })


@parent_required
def activity_edit(request, pk=None):
    player = current_player(request)
    activity = get_object_or_404(Activity, pk=pk, player=player) if pk else None
    is_new = activity is None
    form = ActivityForm(request.POST or None, instance=activity)
    metric_form = MetricValuesForm(request.POST or None, activity=activity)
    if request.method == "POST" and form.is_valid() and metric_form.is_valid():
        with transaction.atomic():
            saved = form.save(commit=False)
            saved.player = player
            saved.save()
            apply_changes(saved, metric_form.changes,
                          reason=metric_form.cleaned_data.get("reason", ""),
                          user=request.user.get_username(), audit_additions=not is_new)
        messages.success(request, "Aktivita uložena." if is_new else "Změny uloženy.")
        return redirect("activity_detail", pk=saved.pk)
    return render(request, "web/activity_form.html", {
        "active_nav": "activities", "form": form, "metric_form": metric_form,
        "activity": activity, "is_new": is_new,
    })
