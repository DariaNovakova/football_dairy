from django.http import Http404
from django.shortcuts import render

from analytics.overview import build_overview
from core.access import player_for
from core.models import ClubPeriod, SeasonSummary
from shared import texts
from shared.enums import Sport
from shared.metric_catalog import METRICS_BY_CODE


def current_player(request):
    player = player_for(request.user)
    if player is None:
        raise Http404("K účtu není přiřazený žádný hráč.")
    return player


def diary(request):
    player = player_for(request.user)
    if player is None:
        return render(request, "web/empty.html", {"active_nav": "diary"})
    periods = ClubPeriod.objects.filter(player=player, date_to__isnull=True)
    context = {
        "active_nav": "diary",
        "overview": build_overview(player),
        "football_club": periods.filter(sport=Sport.FOOTBALL).first(),
        "athletics_club": periods.filter(sport=Sport.ATHLETICS).first(),
        "season_summaries": SeasonSummary.objects.filter(club_period__player=player)
        .select_related("club_period", "season")
        .order_by("season__date_from"),
        "metrics": METRICS_BY_CODE,
        "texts": texts,
    }
    return render(request, "web/diary.html", context)
