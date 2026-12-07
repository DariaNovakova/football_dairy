from django.contrib import admin

from core.models import Activity, ClubPeriod, Player, Season, SeasonSummary

admin.site.register([Player, Season, ClubPeriod, SeasonSummary])


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("date", "activity_type", "duration_min", "rpe_label", "contains_goalkeeping")
    list_filter = ("activity_type",)
