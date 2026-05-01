from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SignUpForm, WordForm
from .models import Word


def signup(request):
    if request.user.is_authenticated:
        return redirect("word-list")

    form = SignUpForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("word-list")

    return render(request, "registration/signup.html", {"form": form})


@login_required
def word_list(request):
    query = request.GET.get("q", "").strip()
    words = Word.objects.filter(user=request.user).order_by("-created_at")
    if query:
        words = words.filter(term__icontains=query)

    return render(request, "vocabulary/word_list.html", {"words": words, "query": query})


@login_required
def word_create(request):
    form = WordForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        word = form.save(commit=False)
        word.user = request.user
        word.save()
        return redirect("word-list")

    return render(request, "vocabulary/word_form.html", {"form": form, "title": "Add word"})


@login_required
def word_update(request, pk):
    word = get_object_or_404(Word, pk=pk, user=request.user)
    form = WordForm(request.POST or None, instance=word)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("word-list")

    return render(request, "vocabulary/word_form.html", {"form": form, "title": "Edit word"})


@login_required
def word_delete(request, pk):
    word = get_object_or_404(Word, pk=pk, user=request.user)

    if request.method == "POST":
        word.delete()
        return redirect("word-list")

    return render(request, "vocabulary/word_confirm_delete.html", {"word": word})
