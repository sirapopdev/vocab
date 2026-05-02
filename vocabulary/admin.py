from django.contrib import admin

from .models import Word


@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ("term", "user", "created_at")
    list_filter = ("user",)
    search_fields = ("term", "meaning", "example", "user__username")
