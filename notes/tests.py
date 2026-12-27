from django.test import TestCase
from django.urls import reverse

from .models import Note


class NoteModelTest(TestCase):
    """Tests the model"""

    def setUp(self):
        self.note = Note.objects.create(
            title="Buy milk", content="Oat, not dairy", color="pink"
        )

    def test_str_returns_title(self):
        self.assertEqual(str(self.note), "Buy milk")

    def test_color_defaults_to_yellow(self):
        note = Note.objects.create(
            title="Do something", content="this is a thing")
        self.assertEqual(note.color, "yellow")


class NoteViewTest(TestCase):
    """Tests the use cases on each page"""

    def setUp(self):
        self.note = Note.objects.create(
            title="Buy milk", content="Oat, not dairy", color="pink"
        )

    def test_view_all_notes(self):
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Buy milk")

    def test_view_a_note(self):
        response = self.client.get(reverse("note_detail", args=[self.note.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Oat, not dairy")

    def test_view_missing_note_returns_404(self):
        response = self.client.get(reverse("note_detail", args=[999]))
        self.assertEqual(response.status_code, 404)

    def test_add_a_note(self):
        response = self.client.post(
            reverse("note_create"),
            {"title": "Call Dad", "content": "Sunday", "color": "blue"},
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertTrue(Note.objects.filter(title="Call Dad").exists())

    def test_add_a_note_without_title_fails(self):
        response = self.client.post(
            reverse("note_create"),
            {"title": "", "content": "Sunday", "color": "blue"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 1)

    def test_edit_a_note(self):
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            {"title": "Buy oat milk", "content": "Two cartons",
             "color": "green"},
        )
        self.assertRedirects(
            response, reverse("note_detail", args=[self.note.pk])
        )
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Buy oat milk")
        self.assertEqual(self.note.color, "green")

    def test_delete_asks_for_confirmation_first(self):
        response = self.client.get(reverse("note_delete", args=[self.note.pk]))
        self.assertContains(response, "Delete this note?")
        self.assertTrue(Note.objects.filter(pk=self.note.pk).exists())

    def test_delete_a_note(self):
        response = self.client.post(
            reverse("note_delete", args=[self.note.pk])
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())
