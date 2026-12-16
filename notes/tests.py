import tempfile

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import (
    AcademicYear,
    Course,
    Semester,
    StudyMaterial,
    Subject,
    Topic,
    Unit,
)


class StudyMaterialModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.course = Course.objects.create(
            course_name="B.Tech",
            branch_name="CSE",
        )
        cls.academic_year = AcademicYear.objects.create(
            year_number=1,
            year_name="1st Year",
            course=cls.course,
        )
        cls.semester = Semester.objects.create(
            semester_number=1,
            semester_name="First Semester",
            semester_code="1-1",
            academic_year=cls.academic_year,
        )
        cls.subject = Subject.objects.create(
            subject_name="Mathematics",
            subject_code="MATH101",
            semester=cls.semester,
        )
        cls.unit = Unit.objects.create(
            unit_number=1,
            unit_title="Algebra",
            subject=cls.subject,
        )
        cls.topic = Topic.objects.create(
            topic_name="Quadratic equations",
            unit=cls.unit,
        )

    def test_same_semester_number_is_allowed_for_another_branch(self):
        other_course = Course.objects.create(
            course_name="B.Tech",
            branch_name="ECE",
        )
        other_year = AcademicYear.objects.create(
            year_number=1,
            year_name="1st Year",
            course=other_course,
        )
        other_semester = Semester.objects.create(
            semester_number=1,
            semester_name="First Semester",
            semester_code="1-1",
            academic_year=other_year,
        )

        self.assertNotEqual(other_semester.academic_year.course, self.course)

    def test_semester_code_must_match_its_number_and_academic_year(self):
        semester = Semester(
            semester_number=1,
            semester_name="First Semester",
            semester_code="1-2",
            academic_year=self.academic_year,
        )

        with self.assertRaises(ValidationError) as error:
            semester.full_clean()

        self.assertIn("semester_number", error.exception.message_dict)

    def make_material(self, **overrides):
        values = {
            "title": "Lecture notes",
            "description": "First unit notes",
            "pdf_file": SimpleUploadedFile(
                "lecture-notes.pdf",
                b"%PDF-1.4 test",
                content_type="application/pdf",
            ),
            "semester": self.semester,
            "subject": self.subject,
            "unit": self.unit,
            "topic": self.topic,
        }
        values.update(overrides)
        return StudyMaterial(**values)

    def test_study_material_accepts_pdf_and_optional_topic(self):
        material = self.make_material(topic=None)

        material.full_clean()

        self.assertEqual(str(material), "Lecture notes - Mathematics")
        self.assertEqual(material.pdf_file.field.upload_to, "notes/")

    def test_study_material_rejects_non_pdf_extension(self):
        material = self.make_material(
            pdf_file=SimpleUploadedFile(
                "lecture-notes.txt",
                b"not a PDF",
                content_type="text/plain",
            )
        )

        with self.assertRaises(ValidationError) as error:
            material.full_clean()

        self.assertIn("pdf_file", error.exception.message_dict)

    def test_study_material_rejects_invalid_pdf_content(self):
        material = self.make_material(
            pdf_file=SimpleUploadedFile(
                "lecture-notes.pdf",
                b"not a PDF",
                content_type="application/pdf",
            )
        )

        with self.assertRaises(ValidationError) as error:
            material.full_clean()

        self.assertIn("pdf_file", error.exception.message_dict)

    def test_study_material_requires_related_records_to_match(self):
        other_semester = Semester.objects.create(
            semester_number=3,
            semester_name="Third Semester",
            semester_code="2-1",
            academic_year=AcademicYear.objects.create(
                year_number=2,
                year_name="2nd Year",
                course=self.course,
            ),
        )
        material = self.make_material(semester=other_semester)

        with self.assertRaises(ValidationError) as error:
            material.full_clean()

        self.assertIn("subject", error.exception.message_dict)


class NotesViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.course = Course.objects.create(
            course_name="B.Tech",
            branch_name="CSE",
        )
        cls.academic_year = AcademicYear.objects.create(
            year_number=1,
            year_name="1st Year",
            course=cls.course,
        )
        cls.semester = Semester.objects.create(
            semester_number=1,
            semester_name="First Semester",
            semester_code="1-1",
            academic_year=cls.academic_year,
        )
        cls.subject = Subject.objects.create(
            subject_name="Mathematics",
            subject_code="MATH101",
            semester=cls.semester,
        )
        cls.unit = Unit.objects.create(
            unit_number=1,
            unit_title="Algebra",
            subject=cls.subject,
        )
        cls.topic = Topic.objects.create(
            topic_name="Quadratic equations",
            unit=cls.unit,
        )
        cls.user = get_user_model().objects.create_user(
            username="notes-uploader",
            email="notes@example.com",
            password="Secure-test-password-2026",
        )

    def setUp(self):
        self.media_directory = tempfile.TemporaryDirectory()
        media_settings = override_settings(MEDIA_ROOT=self.media_directory.name)
        media_settings.enable()
        self.addCleanup(media_settings.disable)
        self.addCleanup(self.media_directory.cleanup)

    def upload_data(self, **overrides):
        data = {
            "title": "Lecture notes",
            "description": "First unit notes",
            "semester": self.semester.pk,
            "subject": self.subject.pk,
            "unit": self.unit.pk,
            "topic": self.topic.pk,
            "pdf_file": SimpleUploadedFile(
                "lecture-notes.pdf",
                b"%PDF-1.4 test",
                content_type="application/pdf",
            ),
        }
        data.update(overrides)
        return data

    def test_academic_navigation_views_render(self):
        routes = (
            ("notes_dashboard", ()),
            ("notes_semester_subjects", (self.semester.pk,)),
            ("notes_subject_units", (self.subject.pk,)),
            ("notes_unit_topics", (self.unit.pk,)),
            ("notes_student_notes", (self.subject.pk,)),
            ("notes_search", ()),
        )

        for route_name, args in routes:
            with self.subTest(route=route_name):
                response = self.client.get(reverse(route_name, args=args))
                self.assertEqual(response.status_code, 200)

    def test_invalid_academic_record_returns_404(self):
        response = self.client.get(
            reverse("notes_semester_subjects", args=[99999])
        )

        self.assertEqual(response.status_code, 404)

    def test_upload_requires_authentication(self):
        response = self.client.get(reverse("notes_upload"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('notes_upload')}",
        )

    def test_authenticated_user_can_upload_and_download_pdf(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("notes_upload"),
            self.upload_data(),
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "PDF notes uploaded successfully.")
        note = StudyMaterial.objects.get(title="Lecture notes")
        self.assertTrue(note.pdf_file.name.startswith("notes/"))

        download_response = self.client.get(
            reverse("notes_download", args=[note.pk])
        )

        self.assertEqual(download_response.status_code, 200)
        self.assertEqual(download_response["Content-Type"], "application/pdf")
        self.assertEqual(b"".join(download_response.streaming_content), b"%PDF-1.4 test")

    def test_invalid_search_filter_shows_error(self):
        response = self.client.get(
            reverse("notes_search"),
            {"semester": "not-an-id"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Choose a valid semester.")
