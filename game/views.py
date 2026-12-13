import random

from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_POST

CHOICES = {
    "rock": ("\U0001FAA8", "Rock"),
    "paper": ("\U0001F4C4", "Paper"),
    "scissors": ("\u2702\uFE0F", "Scissors"),
}
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def _score(request):
    score = request.session.get("score") or {}
    return {"wins": score.get("wins", 0), "losses": score.get("losses", 0), "draws": score.get("draws", 0)}


@require_http_methods(["GET"])
def index(request):
    return render(request, "game/index.html", {"score": _score(request), "choices": CHOICES})


@require_POST
def play(request):
    mine = request.POST.get("choice", "")
    if mine not in CHOICES:
        return redirect("index")

    theirs = random.choice(list(CHOICES))
    score = _score(request)

    if mine == theirs:
        outcome, line = "draw", f"Both picked {CHOICES[mine][1].lower()}. Again."
        score["draws"] += 1
    elif BEATS[mine] == theirs:
        outcome, line = "win", f"{CHOICES[mine][1]} beats {CHOICES[theirs][1].lower()}."
        score["wins"] += 1
    else:
        outcome, line = "loss", f"{CHOICES[theirs][1]} beats {CHOICES[mine][1].lower()}."
        score["losses"] += 1

    request.session["score"] = score
    request.session.modified = True

    return render(
        request,
        "game/index.html",
        {
            "score": score,
            "choices": CHOICES,
            "result": {
                "outcome": outcome,
                "line": line,
                "mine": CHOICES[mine],
                "theirs": CHOICES[theirs],
            },
            "last_choice": mine,
        },
    )


@require_http_methods(["GET", "POST"])
def reset(request):
    request.session["score"] = {"wins": 0, "losses": 0, "draws": 0}
    return redirect("index")


def healthz(request):
    return JsonResponse({"status": "ok"})
