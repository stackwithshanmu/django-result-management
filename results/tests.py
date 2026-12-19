from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import AdminUser, StudentResult


class AdminLoginTests(TestCase):
    def setUp(self):
        self.admin = AdminUser.objects.create(username='admin', password='s3cret-pass')

    def test_password_is_stored_hashed(self):
        self.admin.refresh_from_db()
        self.assertNotEqual(self.admin.password, 's3cret-pass')
        self.assertTrue(self.admin.password.startswith('pbkdf2_sha256$'))
        self.assertTrue(self.admin.check_password('s3cret-pass'))

    def test_correct_login_opens_dashboard(self):
        r = self.client.post(reverse('login'), {'username': 'admin', 'password': 's3cret-pass'})
        self.assertRedirects(r, reverse('dashboard'))

    def test_wrong_password_is_rejected(self):
        r = self.client.post(reverse('login'), {'username': 'admin', 'password': 'nope'})
        self.assertContains(r, 'Invalid username or password!')

    def test_unknown_user_is_rejected(self):
        r = self.client.post(reverse('login'), {'username': 'ghost', 'password': 'x'})
        self.assertContains(r, 'Invalid username or password!')

    def test_dashboard_requires_login(self):
        self.assertRedirects(self.client.get(reverse('dashboard')), reverse('login'))

    def test_saving_again_does_not_double_hash(self):
        first = AdminUser.objects.get(pk=self.admin.pk).password
        self.admin.save()
        self.assertEqual(AdminUser.objects.get(pk=self.admin.pk).password, first)


class StudentResultTests(TestCase):
    def make_student(self, **marks):
        base = dict(tamil_marks=80, english_marks=80, maths_marks=80,
                    physics_marks=80, chemistry_marks=80, biology_marks=80)
        base.update(marks)
        return StudentResult.objects.create(
            student_name='Test', date_of_birth=date(2006, 5, 10), register_number='R1', **base)

    def test_total_percentage_and_pass(self):
        s = self.make_student()
        self.assertEqual(s.total_marks, 480)
        self.assertEqual(float(s.percentage), 80.0)
        self.assertEqual(s.result_status, 'Pass')

    def test_fail_when_any_subject_below_35(self):
        self.assertEqual(self.make_student(maths_marks=34).result_status, 'Fail')

    def test_result_lookup(self):
        self.make_student()
        r = self.client.post(reverse('result_view'), {'register_number': 'R1', 'date_of_birth': '2006-05-10'})
        self.assertContains(r, '480')

    def test_result_lookup_wrong_dob(self):
        self.make_student()
        r = self.client.post(reverse('result_view'), {'register_number': 'R1', 'date_of_birth': '2000-01-01'})
        self.assertContains(r, 'No record found')

    def test_result_view_without_form_redirects_to_search(self):
        self.assertRedirects(self.client.get(reverse('result_view')), reverse('result_search'))
