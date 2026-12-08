from django.test import TestCase
from django.urls import reverse
from authentication.models import CustomUser


class StudentListTests(TestCase):
    def test_registered_student_without_profile_is_listed(self):
        user = CustomUser.objects.create_user(
            username='new-student@example.com',
            email='new-student@example.com',
            password='test-password',
            first_name='New',
            last_name='Student',
            is_student=True,
        )

        response = self.client.get(reverse('list-student'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, user.email)
        self.assertContains(response, 'Incomplete')

    def test_admin_can_delete_registered_student_without_profile(self):
        admin = CustomUser.objects.create_user(
            username='admin@example.com',
            email='admin@example.com',
            password='test-password',
            is_admin=True,
        )
        student = CustomUser.objects.create_user(
            username='student@example.com',
            email='student@example.com',
            password='test-password',
            is_student=True,
        )
        self.client.force_login(admin)

        response = self.client.post(
            reverse('delete-registered-student', args=[student.pk])
        )

        self.assertRedirects(response, reverse('list-student'))
        self.assertFalse(CustomUser.objects.filter(pk=student.pk).exists())
        self.assertTrue(CustomUser.objects.filter(pk=admin.pk).exists())
