from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, MaxValueValidator, MinValueValidator
from django.db import models


class Semester(models.Model):
    semester_number = models.PositiveSmallIntegerField(
        unique=True,
        validators=[MinValueValidator(1), MaxValueValidator(8)],
    )
    semester_name = models.CharField(max_length=30)

    class Meta:
        ordering = ["semester_number"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(semester_number__gte=1, semester_number__lte=8),
                name="semester_number_between_1_and_8",
            ),
        ]

    def __str__(self):
        return self.semester_name


class Subject(models.Model):
    subject_code = models.CharField(max_length=30, unique=True)
    subject_name = models.CharField(max_length=150)
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="subjects",
    )

    class Meta:
        ordering = ["subject_name"]
        constraints = [
            models.UniqueConstraint(
                fields=["semester", "subject_name"],
                name="unique_subject_name_per_semester",
            ),
        ]

    def __str__(self):
        return f"{self.subject_name} ({self.subject_code})"


class Unit(models.Model):
    unit_number = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1)],
    )
    unit_name = models.CharField(max_length=100)
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="units",
    )

    class Meta:
        ordering = ["unit_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["subject", "unit_number"],
                name="unique_unit_number_per_subject",
            ),
        ]

    def __str__(self):
        return f"{self.unit_name} - {self.subject.subject_name}"


class Topic(models.Model):
    topic_name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    unit = models.ForeignKey(
        Unit,
        on_delete=models.CASCADE,
        related_name="topics",
    )

    class Meta:
        ordering = ["topic_name"]
        constraints = [
            models.UniqueConstraint(
                fields=["unit", "topic_name"],
                name="unique_topic_name_per_unit",
            ),
        ]

    def __str__(self):
        return f"{self.topic_name} - {self.unit.unit_name}"


class Student(models.Model):
    full_name = models.CharField(max_length=150)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    graduation_year = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"{self.full_name} ({self.roll_number})"


class Employee(models.Model):
    employee_id = models.CharField(max_length=30, unique=True)
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    date_joined = models.DateField()

    def __str__(self):
        return f"{self.full_name} ({self.employee_id})"


class College(models.Model):
    COLLEGE_TYPE_CHOICES = [
        ("government", "Government"),
        ("private", "Private"),
        ("autonomous", "Autonomous"),
        ("university", "University"),
    ]

    college_name = models.CharField(max_length=200)
    college_code = models.CharField(max_length=30, unique=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    website = models.URLField(blank=True)
    college_type = models.CharField(max_length=20, choices=COLLEGE_TYPE_CHOICES)
    affiliation = models.CharField(max_length=200, blank=True)
    established_year = models.PositiveSmallIntegerField(null=True, blank=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.college_name


class SubjectNote(models.Model):
    SUBJECT_CHOICES = [
        ("Mathematics", "Mathematics"),
        ("Physics", "Physics"),
        ("Chemistry", "Chemistry"),
        ("Computer Science", "Computer Science"),
        ("English", "English"),
    ]

    legacy_subject = models.CharField(
        max_length=50,
        choices=SUBJECT_CHOICES,
        blank=True,
        default="",
    )
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="study_materials",
        null=True,
        blank=True,
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="study_materials",
        null=True,
        blank=True,
    )
    unit = models.ForeignKey(
        Unit,
        on_delete=models.CASCADE,
        related_name="study_materials",
        null=True,
        blank=True,
    )
    topic = models.ForeignKey(
        Topic,
        on_delete=models.SET_NULL,
        related_name="study_materials",
        null=True,
        blank=True,
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    pdf = models.FileField(
        upload_to="subject-notes/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="uploaded_subject_notes",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["-uploaded_at"]

    def clean(self):
        super().clean()
        has_academic_location = any(
            (self.semester_id, self.subject_id, self.unit_id, self.topic_id)
        )
        if not has_academic_location:
            return

        errors = {}
        if not self.semester_id:
            errors["semester"] = "Select a semester for this note."
        if not self.subject_id:
            errors["subject"] = "Select a subject for this note."
        if not self.unit_id:
            errors["unit"] = "Select a unit for this note."

        if self.subject_id and self.semester_id:
            if self.subject.semester_id != self.semester_id:
                errors["subject"] = "The subject must belong to the selected semester."
        if self.unit_id and self.subject_id:
            if self.unit.subject_id != self.subject_id:
                errors["unit"] = "The unit must belong to the selected subject."
        if self.topic_id and self.unit_id:
            if self.topic.unit_id != self.unit_id:
                errors["topic"] = "The topic must belong to the selected unit."

        if errors:
            raise ValidationError(errors)

    @property
    def display_subject(self):
        return self.subject.subject_name if self.subject_id else self.legacy_subject

    def __str__(self):
        subject_name = self.display_subject or "Uncategorized"
        return f"{subject_name}: {self.title}"
