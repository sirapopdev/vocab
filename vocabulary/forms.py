from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Word


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "password1", "password2"]


class WordForm(forms.ModelForm):
    class Meta:
        model = Word
        fields = ["term", "meaning", "example"]
