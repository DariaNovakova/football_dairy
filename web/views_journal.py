from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone

from core.access import role_for
from development.forms import JournalEntryForm
from web.views import current_player


def journal_new(request):
    player = current_player(request)
    initial = {"date": timezone.localdate(), "activity": request.GET.get("activity")}
    form = JournalEntryForm(request.POST or None, player=player, initial=initial)
    if request.method == "POST" and form.is_valid():
        entry = form.save(commit=False)
        entry.player = player
        entry.author = request.user
        entry.author_role = role_for(request.user)
        entry.save()
        messages.success(request, "Zápis uložen.")
        return redirect("diary")
    return render(request, "web/journal_form.html", {"active_nav": "diary", "form": form})
