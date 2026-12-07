"""Baseline data od Dari (zadání 7. 12. 2026). Hodnoty value_raw přesně tak, jak byly nahlášeny."""
from datetime import date

from shared.enums import ActivityType, Foot, MatchFormat, Sport

PLAYER = {
    "first_name": "Sebastian",
    "last_name": "Novák",
    "dominant_foot": Foot.RIGHT,
    "jersey_number": 17,
    "note": "Univerzální útočný hráč: levé křídlo i útok.",
}

SEASONS = [
    {"label": "2025/26", "date_from": date(2025, 7, 1), "date_to": date(2026, 6, 30)},
    {"label": "2026/27", "date_from": date(2026, 7, 1), "date_to": date(2027, 6, 30)},
]

CLUB_PERIODS = [
    {
        "key": "spoje",
        "club": "FK Spoje Praha",
        "sport": Sport.FOOTBALL,
        "team_category": "mladší žáci",
        "competition": "5. liga mladší žáci",
        "match_format": MatchFormat.SEVEN,
        "level_note": "Nižší soutěžní úroveň",
        "pitch_note": "Menší hřiště, menší míč, 7 hráčů",
        "date_to": date(2026, 8, 31),
        "summary": {"season": "2025/26", "matches": 20, "minutes": 1402, "goals": 48,
                    "source": "Dari (zadání 7. 12. 2026)"},
    },
    {
        "key": "slavoj",
        "club": "FK Slavoj Vyšehrad",
        "sport": Sport.FOOTBALL,
        "team_category": "U14",
        "competition": "2. česká liga žáků U14 – skupina B",
        "match_format": MatchFormat.ELEVEN,
        "pitch_note": "Velké hřiště, větší míč, vyšší tempo",
        "date_from": date(2026, 9, 1),
        "summary": {"season": "2026/27", "matches": 7, "minutes": 459, "goals": 1,
                    "source": "Hráčský profil (stav k listopadu 2026)"},
    },
    {
        "key": "jeseniova",
        "club": "SK Jeseniova",
        "sport": Sport.ATHLETICS,
    },
]

ACTIVITIES = [
    {
        "club_period": "slavoj",
        "date": date(2026, 11, 26),
        "duration_min": 110,
        "activity_type": ActivityType.TEAM_TRAINING,
        "sub_type": "Technical Training",
        "report_position": "Left Winger",
        "rpe_label": "Somewhat hard",
        "source_note": "PDF Training Report Nov 26 2026 + screenshoty aplikace Playermaker",
        "note": "Baseline: první zaznamenaná aktivita.",
        "metrics": {
            "ball_touches": "632", "touches_left": "223", "touches_right": "409",
            "touch_pct_left": "35 %", "touch_pct_right": "65 %",
            "total_distance": "7,8 km", "sprint_distance": "598,8 m", "acc_dec": "68",
            "work_rate": "70,9 m/min", "top_speed": "26,6 km/h", "sprints": "57",
            "kicking_power_left": "59,8 km/h", "kicking_power_right": "62,6 km/h",
            "turns_left": "49", "turns_back": "60", "turns_right": "36", "turns_intense": "11",
            "turn_entry_speed_avg": "10,8 km/h", "turn_exit_speed_avg": "5,4 km/h",
        },
    },
    {
        "club_period": None,
        "date": date(2026, 11, 28),
        "duration_min": 78,
        "activity_type": ActivityType.FRIENDLY_PLAY,
        "sub_type": "Friendly Play / Free Play",
        "contains_goalkeeping": True,
        "rpe_label": "Easy",
        "source_note": "Aplikace Playermaker (údaje od Dari)",
        "note": "Volná hra s kamarádem, část času v brance. Nesrovnávat přímo s týmovým tréninkem.",
        "metrics": {
            "ball_touches": "333", "touches_left": "81", "touches_right": "252",
            "touch_pct_left": "24 %", "touch_pct_right": "76 %",
            "total_distance": "5,4 km", "sprint_distance": "491 m", "acc_dec": "60",
            "top_speed": "24,8 km/h", "sprints": "62",
            "kicking_power_left": "58,3 km/h", "kicking_power_right": "65,9 km/h",
            "turns_left": "54", "turns_back": "114", "turns_right": "49", "turns_intense": "20",
            "turn_entry_speed_avg": "10,8 km/h", "turn_exit_speed_avg": "5,4 km/h",
        },
    },
]
