from django import forms

from .models import StudyMaterial


class StudyMaterialForm(forms.ModelForm):
    class Meta:
        model = StudyMaterial
        fields = [
            "title",
            "description",
            "semester",
            "subject",
            "unit",
            "topic",
            "pdf_file",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "pdf_file": forms.ClearableFileInput(
                attrs={"accept": "application/pdf,.pdf"}
            ),
        }
