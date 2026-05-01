from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Word


class WordListViewTests(TestCase):
    def test_requires_login(self):
        response = self.client.get(reverse("word-list"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response["Location"])

    def test_shows_only_current_user_words(self):
        user = User.objects.create_user(username="alice", password="password123")
        other_user = User.objects.create_user(username="bob", password="password123")

        Word.objects.create(user=user, term="apple", meaning="fruit")
        Word.objects.create(user=other_user, term="banana", meaning="yellow fruit")

        self.client.login(username="alice", password="password123")
        response = self.client.get(reverse("word-list"))

        self.assertContains(response, "apple")
        self.assertNotContains(response, "banana")

    def test_search_filters_current_user_words(self):
        user = User.objects.create_user(username="alice", password="password123")
        Word.objects.create(user=user, term="apple", meaning="fruit")
        Word.objects.create(user=user, term="banana", meaning="yellow fruit")
        self.client.login(username="alice", password="password123")

        response = self.client.get(reverse("word-list"), {"q": "app"})

        self.assertContains(response, "apple")
        self.assertNotContains(response, "banana")


class WordCreateViewTests(TestCase):
    def test_requires_login(self):
        response = self.client.get(reverse("word-create"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response["Location"])

    def test_logged_in_user_can_create_word(self):
        user = User.objects.create_user(username="alice", password="password123")
        self.client.login(username="alice", password="password123")

        response = self.client.post(
            reverse("word-create"),
            {
                "term": "hello",
                "meaning": "greeting",
                "example": "Hello, world.",
            },
        )

        self.assertRedirects(response, reverse("word-list"))
        word = Word.objects.get(term="hello")
        self.assertEqual(word.user, user)
        self.assertEqual(word.meaning, "greeting")


class WordUpdateViewTests(TestCase):
    def test_owner_can_edit_own_word(self):
        user = User.objects.create_user(username="alice", password="password123")
        word = Word.objects.create(user=user, term="hello", meaning="greeting")
        self.client.login(username="alice", password="password123")

        response = self.client.post(
            reverse("word-update", args=[word.pk]),
            {
                "term": "hello",
                "meaning": "a greeting",
                "example": "Hello there.",
            },
        )

        self.assertRedirects(response, reverse("word-list"))
        word.refresh_from_db()
        self.assertEqual(word.meaning, "a greeting")
        self.assertEqual(word.example, "Hello there.")

    def test_user_cannot_edit_another_users_word(self):
        owner = User.objects.create_user(username="alice", password="password123")
        User.objects.create_user(username="bob", password="password123")
        word = Word.objects.create(user=owner, term="hello", meaning="greeting")
        self.client.login(username="bob", password="password123")

        response = self.client.post(
            reverse("word-update", args=[word.pk]),
            {
                "term": "changed",
                "meaning": "changed",
                "example": "changed",
            },
        )

        self.assertEqual(response.status_code, 404)
        word.refresh_from_db()
        self.assertEqual(word.term, "hello")
        self.assertEqual(word.meaning, "greeting")


class WordDeleteViewTests(TestCase):
    def test_owner_can_delete_own_word(self):
        user = User.objects.create_user(username="alice", password="password123")
        word = Word.objects.create(user=user, term="hello", meaning="greeting")
        self.client.login(username="alice", password="password123")

        response = self.client.post(reverse("word-delete", args=[word.pk]))

        self.assertRedirects(response, reverse("word-list"))
        self.assertFalse(Word.objects.filter(pk=word.pk).exists())

    def test_user_cannot_delete_another_users_word(self):
        owner = User.objects.create_user(username="alice", password="password123")
        User.objects.create_user(username="bob", password="password123")
        word = Word.objects.create(user=owner, term="hello", meaning="greeting")
        self.client.login(username="bob", password="password123")

        response = self.client.post(reverse("word-delete", args=[word.pk]))

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Word.objects.filter(pk=word.pk).exists())


class SignUpViewTests(TestCase):
    def test_user_can_signup(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "charlie",
                "password1": "strong-password-123",
                "password2": "strong-password-123",
            },
        )

        self.assertRedirects(response, reverse("word-list"))
        self.assertTrue(User.objects.filter(username="charlie").exists())
