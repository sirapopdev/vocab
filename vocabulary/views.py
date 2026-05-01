from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Word


@login_required
def word_list(request):
    words = Word.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "vocabulary/word_list.html", {"words": words})
