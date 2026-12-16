from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.core.validators import FileExtensionValidator

from .models import College, Semester, Student, SubjectNote, Subject, Topic, Unit


class EmailAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        label="Username or email",
        widget=forms.TextInput(
            attrs={
                "placeholder": "Username or name@example.com",
                "autocomplete": "username",
            }
        ),
    )


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "full_name",
            "roll_number",
            "email",
            "department",
            "graduation_year",
        ]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "e.g. Alex Morgan"}),
            "roll_number": forms.TextInput(attrs={"placeholder": "e.g. CS-2026-001"}),
            "email": forms.EmailInput(attrs={"placeholder": "student@example.com"}),
            "department": forms.TextInput(attrs={"placeholder": "e.g. Computer Science"}),
            "graduation_year": forms.NumberInput(attrs={"min": 2020, "max": 2040}),
        }


class CollegeForm(forms.ModelForm):
    class Meta:
        model = College
        fields = [
            "college_name",
            "college_code",
            "email",
            "phone",
            "website",
            "college_type",
            "affiliation",
            "established_year",
            "address",
        ]
        widgets = {
            "address": forms.Textarea(attrs={"rows": 4}),
            "established_year": forms.NumberInput(attrs={"min": 1000}),
        }


class SubjectNoteForm(forms.ModelForm):
    subject = forms.ChoiceField(
        choices=SubjectNote.SUBJECT_CHOICES,
        label="Subject",
    )
    pdf = forms.FileField(
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
        widget=forms.ClearableFileInput(
            attrs={"accept": "application/pdf,.pdf"}
        ),
    )

    class Meta:
        model = SubjectNote
        fields = ["title", "pdf"]
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "e.g. Chapter 4 worksheet"}
            ),
        }

    def save(self, commit=True):
        note = super().save(commit=False)
        note.legacy_subject = self.cleaned_data["subject"]
        if commit:
            note.save()
            self.save_m2m()
        return note


class StudyMaterialForm(forms.ModelForm):
    class Meta:
        model = SubjectNote
        fields = [
            "semester",
            "subject",
            "unit",
            "topic",
            "title",
            "description",
            "pdf",
        ]
        widgets = {
            "semester": forms.Select(attrs={"class": "form-control"}),
            "subject": forms.Select(attrs={"class": "form-control"}),
            "unit": forms.Select(attrs={"class": "form-control"}),
            "topic": forms.Select(attrs={"class": "form-control"}),
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "e.g. Unit 2 lecture notes",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Add a short description (optional)",
                }
            ),
            "pdf": forms.ClearableFileInput(
                attrs={"class": "form-control", "accept": "application/pdf,.pdf"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["semester"].queryset = Semester.objects.order_by(
            "semester_number"
        )
        self.fields["subject"].queryset = Subject.objects.select_related(
            "semester"
        ).order_by("semester__semester_number", "subject_name")
        self.fields["unit"].queryset = Unit.objects.select_related(
            "subject", "subject__semester"
        ).order_by("subject__semester__semester_number", "subject__subject_name", "unit_number")
        self.fields["topic"].queryset = Topic.objects.select_related(
            "unit", "unit__subject"
        ).order_by("unit__subject__subject_name", "unit__unit_number", "topic_name")
        for field_name in ("semester", "subject", "unit", "title", "pdf"):
            self.fields[field_name].required = True

    def clean_pdf(self):
        pdf = self.cleaned_data["pdf"]
        if pdf.read(5) != b"%PDF-":
            raise forms.ValidationError("Upload a valid PDF file.")
        pdf.seek(0)
        return pdf