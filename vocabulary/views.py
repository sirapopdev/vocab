from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import WordForm
from .models import Word


@login_required
def word_list(request):
    words = Word.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "vocabulary/word_list.html", {"words": words})


@login_required
def word_create(request):
    form = WordForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        word = form.save(commit=False)
        word.user = request.user
        word.save()
        return redirect("word-list")

    return render(request, "vocabulary/word_form.html", {"form": form})
