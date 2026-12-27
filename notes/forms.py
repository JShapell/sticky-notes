from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    """Form for adding and editing a note."""

    class Meta:
        model = Note
        fields = ["title", "content", "color"]
