from django import forms

from core.models import Activity
from shared.rpe import RPE_LABEL_TO_CR10, to_cr10

RPE_CHOICES = [("", "—")] + [(label, f"{label} ({cr10})") for label, cr10 in RPE_LABEL_TO_CR10.items()]


class ActivityForm(forms.ModelForm):
    rpe_label = forms.ChoiceField(label="Subjektivní náročnost", choices=RPE_CHOICES, required=False)

    class Meta:
        model = Activity
        fields = [
            "date", "start_time", "activity_type", "duration_min", "sub_type", "report_position",
            "contains_goalkeeping", "rpe_label", "surface", "weather", "conditions_note",
            "source_note", "note",
        ]
        labels = {
            "date": "Datum", "start_time": "Začátek", "activity_type": "Typ aktivity",
            "duration_min": "Délka (min)", "sub_type": "Typ v reportu (např. Technical Training)",
            "report_position": "Pozice v reportu", "contains_goalkeeping": "Část času v brance",
            "surface": "Povrch", "weather": "Počasí", "conditions_note": "Podmínky",
            "source_note": "Zdroj dat", "note": "Poznámka",
        }
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "note": forms.Textarea(attrs={"rows": 3}),
        }

    def save(self, commit=True):
        activity = super().save(commit=False)
        activity.rpe_cr10 = to_cr10(activity.rpe_label)
        if commit:
            activity.save()
        return activity
