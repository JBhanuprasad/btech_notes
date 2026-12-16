from django.core.exceptions import ValidationError
from django.core.validators import (
    FileExtensionValidator,
    MaxValueValidator,
    MinValueValidator,
)
from django.db import models


YEAR_NUMBER_CHOICES = [
    (1, "1st Year"),
    (2, "2nd Year"),
    (3, "3rd Year"),
    (4, "4th Year"),
]
YEAR_NAME_CHOICES = [(label, label) for _, label in YEAR_NUMBER_CHOICES]
YEAR_NAME_BY_NUMBER = dict(YEAR_NUMBER_CHOICES)

SEMESTER_CODE_CHOICES = [
    ("1-1", "1-1"),
    ("1-2", "1-2"),
    ("2-1", "2-1"),
    ("2-2", "2-2"),
    ("3-1", "3-1"),
    ("3-2", "3-2"),
    ("4-1", "4-1"),
    ("4-2", "4-2"),
]
SEMESTER_NUMBER_BY_CODE = {
    f"{year}-{term}": (year - 1) * 2 + term
    for year in range(1, 5)
    for term in (1, 2)
}


def validate_pdf_content(value):
    position = value.tell()
    try:
        header = value.read(5)
    finally:
        value.seek(position)

    if header != b"%PDF-":
        raise ValidationError("Upload a valid PDF file.", code="invalid_pdf")


class Course(models.Model):
    course_name = models.CharField(max_length=100, default="B.Tech")
    branch_name = models.CharField(max_length=50)

    class Meta:
        ordering = ["course_name", "branch_name"]
        constraints = [
            models.UniqueConstraint(
                fields=["course_name", "branch_name"],
                name="notes_unique_course_branch",
            ),
        ]

    def __str__(self):
        return f"{self.course_name} - {self.branch_name}"


class AcademicYear(models.Model):
    year_number = models.PositiveSmallIntegerField(
        choices=YEAR_NUMBER_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(4)],
    )
    year_name = models.CharField(max_length=20, choices=YEAR_NAME_CHOICES)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="academic_years",
    )

    class Meta:
        ordering = ["year_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["course", "year_number"],
                name="notes_unique_year_number_per_course",
            ),
            models.CheckConstraint(
                condition=models.Q(year_number__gte=1, year_number__lte=4),
                name="notes_academic_year_number_range",
            ),
        ]

    def clean(self):
        super().clean()
        expected_name = YEAR_NAME_BY_NUMBER.get(self.year_number)
        if expected_name and self.year_name != expected_name:
            raise ValidationError(
                {"year_name": "The year name must match the selected year number."}
            )

    def __str__(self):
        return f"{self.course} - {self.year_name}"


class Semester(models.Model):
    semester_number = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(8)],
    )
    semester_name = models.CharField(max_length=50)
    semester_code = models.CharField(
        max_length=3,
        choices=SEMESTER_CODE_CHOICES,
    )
    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
        related_name="semesters",
    )

    class Meta:
        ordering = ["academic_year__course__branch_name", "semester_number"]
        verbose_name_plural = "semesters"
        constraints = [
            models.UniqueConstraint(
                fields=["academic_year", "semester_number"],
                name="notes_unique_semester_number_per_year",
            ),
            models.UniqueConstraint(
                fields=["academic_year", "semester_code"],
                name="notes_unique_semester_code_per_year",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(semester_code="1-1", semester_number=1)
                    | models.Q(semester_code="1-2", semester_number=2)
                    | models.Q(semester_code="2-1", semester_number=3)
                    | models.Q(semester_code="2-2", semester_number=4)
                    | models.Q(semester_code="3-1", semester_number=5)
                    | models.Q(semester_code="3-2", semester_number=6)
                    | models.Q(semester_code="4-1", semester_number=7)
                    | models.Q(semester_code="4-2", semester_number=8)
                ),
                name="notes_semester_code_matches_number",
            ),
        ]

    def clean(self):
        super().clean()
        errors = {}
        expected_number = SEMESTER_NUMBER_BY_CODE.get(self.semester_code)

        if expected_number is None:
            errors["semester_code"] = "Choose one of the supported semester codes."
        elif self.semester_number != expected_number:
            errors["semester_number"] = (
                "The semester number must match the selected semester code."
            )

        if self.academic_year_id and self.semester_code:
            code_year = int(self.semester_code.split("-", 1)[0])
            if self.academic_year.year_number != code_year:
                errors["academic_year"] = (
                    "The semester code must match the academic year."
                )

        if errors:
            raise ValidationError(errors)

    def __str__(self):
        if self.academic_year_id:
            return (
                f"{self.academic_year} - Semester {self.semester_code}: "
                f"{self.semester_name}"
            )
        return f"Semester {self.semester_number}: {self.semester_name}"


class Subject(models.Model):
    subject_name = models.CharField(max_length=150)
    subject_code = models.CharField(max_length=30, unique=True)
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
                name="notes_unique_subject_name_per_semester",
            ),
        ]

    def __str__(self):
        return f"{self.subject_name} ({self.subject_code}) - {self.semester}"


class Unit(models.Model):
    unit_number = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1)],
    )
    unit_title = models.CharField(max_length=150)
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
                name="notes_unique_unit_number_per_subject",
            ),
        ]

    def __str__(self):
        return f"Unit {self.unit_number}: {self.unit_title}"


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
                name="notes_unique_topic_name_per_unit",
            ),
        ]

    def __str__(self):
        return f"{self.topic_name} - Unit {self.unit.unit_number}"


class StudyMaterial(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    pdf_file = models.FileField(
        upload_to="notes/",
        validators=[
            FileExtensionValidator(allowed_extensions=["pdf"]),
            validate_pdf_content,
        ],
    )
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="study_materials",
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="notes",
    )
    unit = models.ForeignKey(
        Unit,
        on_delete=models.CASCADE,
        related_name="study_materials",
    )
    topic = models.ForeignKey(
        Topic,
        on_delete=models.SET_NULL,
        related_name="study_materials",
        null=True,
        blank=True,
    )
    uploaded_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_date"]

    def clean(self):
        super().clean()
        errors = {}

        if self.semester_id and self.subject_id:
            if self.subject.semester_id != self.semester_id:
                errors["subject"] = "The subject must belong to the selected semester."

        if self.subject_id and self.unit_id:
            if self.unit.subject_id != self.subject_id:
                errors["unit"] = "The unit must belong to the selected subject."

        if self.unit_id and self.topic_id:
            if self.topic.unit_id != self.unit_id:
                errors["topic"] = "The topic must belong to the selected unit."

        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return f"{self.title} - {self.subject.subject_name}"