from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Department

class RootRedirectTests(TestCase):
    def test_root_redirects_to_semester_list(self):
        response = self.client.get(reverse('home'))

        self.assertRedirects(
            response,
            reverse('semester_list'),
            fetch_redirect_response=False,
        )

    def test_student_login_page_renders(self):
        response = self.client.get(reverse('student_login'))

        self.assertEqual(response.status_code, 200)

    def test_semester_list_renders_and_logout_works(self):
        user = get_user_model().objects.create_user(
            username='student',
            password='test-password',
        )
        self.client.force_login(user)

        response = self.client.get(reverse('semester_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse('student_logout'))

        self.client.get(reverse('student_logout'))
        self.assertNotIn('_auth_user_id', self.client.session)


class CurriculumTests(TestCase):
    def test_departments_have_eight_semesters_with_only_verified_subjects(self):
        departments = Department.objects.prefetch_related('semesters__subjects').all()

        self.assertEqual(departments.count(), 7)
        for department in departments:
            semesters = list(department.semesters.all())
            self.assertEqual([semester.number for semester in semesters], list(range(1, 9)))
            for semester in semesters:
                if semester.number <= 4:
                    self.assertTrue(semester.subjects.exists())
                else:
                    self.assertFalse(semester.subjects.exists())

    def test_department_page_shows_verified_curriculum_and_empty_later_semesters(self):
        user = get_user_model().objects.create_user(
            username='curriculum-student',
            password='test-password',
        )
        self.client.force_login(user)

        response = self.client.get(
            reverse(
                'department_semesters',
                kwargs={'department_slug': 'computer-science-engineering'},
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Semester 8')
        self.assertContains(response, 'Advanced Data Structures')
        self.assertContains(response, 'No verified official subjects are available')
