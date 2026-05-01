from django.urls import path

from . import views


urlpatterns = [
    path("", views.word_list, name="word-list"),
    path("words/new/", views.word_create, name="word-create"),
]
