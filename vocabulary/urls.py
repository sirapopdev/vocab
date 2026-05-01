from django.urls import path

from . import views


urlpatterns = [
    path("", views.word_list, name="word-list"),
    path("words/new/", views.word_create, name="word-create"),
    path("words/<int:pk>/edit/", views.word_update, name="word-update"),
    path("words/<int:pk>/delete/", views.word_delete, name="word-delete"),
]
