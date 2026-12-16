from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import College, Semester, Subject, SubjectNote, Topic, Unit


class SubjectNoteTests(TestCase):
    def test_subject_notes_page_shows_pdf_upload_form(self):
        response = self.client.get(reverse("student_notes"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Reference PDFs")
        self.assertContains(response, "Upload PDF")

    def test_student_can_upload_pdf_note(self):
        pdf = SimpleUploadedFile(
            "quadratic-equations.pdf",
            b"%PDF-1.4 test",
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("student_notes"),
            {
                "subject": "Mathematics",
                "title": "Quadratic Equations",
                "pdf": pdf,
            },
        )

        self.assertRedirects(response, reverse("student_notes"))
        self.assertTrue(
            SubjectNote.objects.filter(
                legacy_subject="Mathematics",
                title="Quadratic Equations",
            ).exists()
        )


class SemesterNotesTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="notes-student",
            email="notes@example.com",
            password="Secure-test-password-2026",
        )
        self.semester = Semester.objects.get(semester_number=1)
        self.subject = Subject.objects.create(
            subject_code="PHY101",
            subject_name="Physics",
            semester=self.semester,
        )
        self.unit = Unit.objects.create(
            unit_number=1,
            unit_name="Mechanics",
            subject=self.subject,
        )
        self.topic = Topic.objects.create(
            topic_name="Motion",
            description="Motion and kinematics",
            unit=self.unit,
        )

    def test_landing_page_lists_all_eight_semesters(self):
        response = self.client.get(reverse("semester_notes"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["semesters"].count(), 8)
        self.assertContains(response, "Semester 8")

    def test_student_can_browse_subject_units_and_topics(self):
        semester_response = self.client.get(
            reverse("semester_subjects", args=[self.semester.pk])
        )
        subject_response = self.client.get(
            reverse("subject_units", args=[self.subject.pk])
        )
        unit_response = self.client.get(
            reverse("unit_topics", args=[self.unit.pk])
        )

        self.assertContains(semester_response, "Physics")
        self.assertContains(subject_response, "Mechanics")
        self.assertContains(unit_response, "Motion")

    def test_search_matches_subject_names_and_pdf_titles(self):
        note = SubjectNote.objects.create(
            semester=self.semester,
            subject=self.subject,
            unit=self.unit,
            topic=self.topic,
            title="Kinematics reference",
        )

        response = self.client.get(reverse("semester_notes"), {"q": "Kinematics"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Kinematics reference")
        self.assertContains(response, "Physics")

    def test_authenticated_student_can_upload_pdf_notes(self):
        self.client.force_login(self.user)
        pdf = SimpleUploadedFile(
            "motion.pdf",
            b"%PDF-1.4 test document",
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("study_material_upload"),
            {
                "semester": self.semester.pk,
                "subject": self.subject.pk,
                "unit": self.unit.pk,
                "topic": self.topic.pk,
                "title": "Motion notes",
                "description": "Lecture notes",
                "pdf": pdf,
            },
        )

        self.assertRedirects(
            response,
            reverse("unit_topics", args=[self.unit.pk]),
        )
        note = SubjectNote.objects.get(title="Motion notes")
        self.addCleanup(note.pdf.delete, save=False)
        self.assertEqual(note.uploaded_by, self.user)
        self.assertEqual(note.topic, self.topic)

    def test_upload_rejects_unit_from_another_subject(self):
        other_subject = Subject.objects.create(
            subject_code="CHEM101",
            subject_name="Chemistry",
            semester=self.semester,
        )
        other_unit = Unit.objects.create(
            unit_number=1,
            unit_name="Atomic structure",
            subject=other_subject,
        )
        self.client.force_login(self.user)
        pdf = SimpleUploadedFile(
            "motion.pdf",
            b"%PDF-1.4 test document",
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("study_material_upload"),
            {
                "semester": self.semester.pk,
                "subject": self.subject.pk,
                "unit": other_unit.pk,
                "title": "Mismatched notes",
                "pdf": pdf,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "unit must belong to the selected subject")
        self.assertFalse(SubjectNote.objects.filter(title="Mismatched notes").exists())

    def test_upload_requires_student_login(self):
        response = self.client.get(reverse("study_material_upload"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('study_material_upload')}",
        )


class CollegeAccessTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="campus-admin",
            email="admin@example.com",
            password="Secure-test-password-2026",
        )

    def test_anonymous_user_is_sent_to_login(self):
        response = self.client.get(reverse("college_form"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('college_form')}",
        )

    def test_email_login_continues_to_app_launcher(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "admin@example.com",
                "password": "Secure-test-password-2026",
            },
        )

        self.assertRedirects(response, reverse("home"))

    def test_username_login_continues_to_app_launcher(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "campus-admin",
                "password": "Secure-test-password-2026",
            },
        )

        self.assertRedirects(response, reverse("home"))

    def test_app_launcher_requires_login(self):
        response = self.client.get(reverse("home"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('home')}",
        )

    def test_authenticated_user_can_open_app_launcher(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Choose an app")
        self.assertContains(response, reverse("student_details"))
        self.assertContains(response, reverse("college_form"))
        self.assertContains(response, "Preview only")

    def test_authenticated_user_can_save_college_details(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("college_form"),
            {
                "college_name": "Northview College",
                "college_code": "NVC101",
                "email": "contact@northview.edu",
                "phone": "555-0101",
                "college_type": "private",
                "address": "10 Campus Road",
            },
        )

        self.assertRedirects(response, reverse("college_form"))
        self.assertTrue(
            College.objects.filter(college_code="NVC101").exists()
        )
