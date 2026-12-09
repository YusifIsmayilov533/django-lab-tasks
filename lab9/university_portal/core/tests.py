from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Faculty, Course, Student
from .forms import StudentForm, FeedbackForm


class ModelAndFormTests(TestCase):
    """Modellərin və formaların validasiya məntiqini yoxlayan Unit testlər."""

    def setUp(self):
        self.faculty = Faculty.objects.create(
            name="İnformasiya Texnologiyaları",
            code="IT",
            dean_name="Prof. Rəşad Əliyev"
        )
        self.course = Course.objects.create(
            title="Müasir Proqramlaşdırma (Django)",
            code="IT-204",
            credits=6
        )

    def test_student_creation_and_relations(self):
        student = Student.objects.create(
            full_name="Yusif İsmayılov",
            student_id="AZ202601",
            gpa=Decimal("87.50"),
            is_active=True,
            faculty=self.faculty
        )
        student.courses.add(self.course)

        self.assertEqual(Student.objects.count(), 1)
        self.assertEqual(student.faculty.code, "IT")
        self.assertEqual(student.courses.count(), 1)

    def test_student_form_valid_data(self):
        form = StudentForm(data={
            'full_name': 'Əli Məmmədov',
            'student_id': 'AZ202602',
            'gpa': '91.00',
            'faculty': self.faculty.id,
            'courses': [self.course.id],
            'is_active': True,
        })
        self.assertTrue(form.is_valid())

    def test_student_form_invalid_gpa(self):
        form = StudentForm(data={
            'full_name': 'Səhv Bal',
            'student_id': 'AZ202699',
            'gpa': '115.00',
            'faculty': self.faculty.id,
            'courses': [self.course.id],
            'is_active': True,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('gpa', form.errors)

    def test_feedback_form_short_message_validation(self):
        form = FeedbackForm(data={
            'full_name': 'Test İstifadəçi',
            'email': 'test@azmiu.edu.az',
            'subject': 'exam',
            'message': 'Qısa'
        })
        self.assertFalse(form.is_valid())
        self.assertIn('message', form.errors)


class ViewAndAuthTests(TestCase):
    """Görünüşləri (CBV) və giriş icazələrini (LoginRequiredMixin) yoxlayan testlər."""

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='TestPassword123')
        self.faculty = Faculty.objects.create(
            name="İnformasiya Texnologiyaları",
            code="IT",
            dean_name="Prof. Rəşad Əliyev"
        )
        self.course = Course.objects.create(
            title="Kompüter Şəbəkələri",
            code="IT-201",
            credits=5
        )

    def test_student_list_page_status_code(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/student_list.html')

    def test_add_student_redirects_anonymous_user(self):
        response = self.client.get(reverse('add_student'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_authenticated_user_can_create_student(self):
        self.client.login(username='testuser', password='TestPassword123')
        response = self.client.post(reverse('add_student'), data={
            'full_name': 'Aysel Həsənova',
            'student_id': 'AZ202603',
            'gpa': '84.20',
            'faculty': self.faculty.id,
            'courses': [self.course.id],
            'is_active': True,
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Student.objects.filter(student_id='AZ202603').exists())


class StudentAPITests(APITestCase):
    """Django REST Framework API endpoint-lərini yoxlayan inteqrasiya testləri."""

    def setUp(self):
        self.faculty = Faculty.objects.create(
            name="İnformasiya Texnologiyaları",
            code="IT",
            dean_name="Prof. Rəşad Əliyev"
        )
        self.course = Course.objects.create(
            title="Verilənlər Bazası Sistemləri",
            code="IT-202",
            credits=5
        )
        self.list_url = reverse('api_student_list')

    def test_api_get_students_list(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_api_create_student_success(self):
        payload = {
            'full_name': 'Kamran Vəliyev',
            'student_id': 'AZ202604',
            'gpa': '79.50',
            'is_active': True,
            'faculty': self.faculty.id,
            'courses': [self.course.id],
        }
        response = self.client.post(self.list_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Student.objects.count(), 1)
        self.assertEqual(response.data['full_name'], 'Kamran Vəliyev')

    def test_api_create_student_invalid_gpa_returns_400(self):
        payload = {
            'full_name': 'Yanlış GPA Tələbə',
            'student_id': 'AZ202605',
            'gpa': '150.00',
            'is_active': True,
            'faculty': self.faculty.id,
            'courses': [self.course.id],
        }
        response = self.client.post(self.list_url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('gpa', response.data)