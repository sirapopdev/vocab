from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Word


class WordListViewTests(TestCase):
    def test_requires_login(self):
        response = self.client.get(reverse("word-list"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_shows_only_current_user_words(self):
        user = User.objects.create_user(username="alice", password="password123")
        other_user = User.objects.create_user(username="bob", password="password123")

        Word.objects.create(user=user, term="apple", meaning="แอปเปิล")
        Word.objects.create(user=other_user, term="banana", meaning="กล้วย")

        self.client.login(username="alice", password="password123")
        response = self.client.get(reverse("word-list"))

        self.assertContains(response, "apple")
        self.assertNotContains(response, "banana")


class WordCreateViewTests(TestCase):
    def test_requires_login(self):
        response = self.client.get(reverse("word-create"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response["Location"])

    def test_logged_in_user_can_create_word(self):
        user = User.objects.create_user(username="alice", password="password123")
        self.client.login(username="alice", password="password123")

        response = self.client.post(
            reverse("word-create"),
            {
                "term": "hello",
                "meaning": "สวัสดี",
                "example": "Hello, world.",
            },
        )

        self.assertRedirects(response, reverse("word-list"))
        word = Word.objects.get(term="hello")
        self.assertEqual(word.user, user)
        self.assertEqual(word.meaning, "สวัสดี")
