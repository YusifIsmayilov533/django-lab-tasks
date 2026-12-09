from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import generics
from .models import Student, Faculty, Course
from .forms import StudentForm, FeedbackForm, RegisterForm
from .serializers import StudentSerializer, FacultySerializer, CourseSerializer


def ensure_default_options():
    if not Faculty.objects.exists():
        Faculty.objects.create(name="İnformasiya Texnologiyaları", code="IT", dean_name="Prof. Rəşad Əliyev")
        Faculty.objects.create(name="İqtisadiyyat və İdarəetmə", code="ECON", dean_name="Dos. Leyla Kərimova")
    if not Course.objects.exists():
        Course.objects.create(title="Müasir Proqramlaşdırma (Django)", code="IT-204", credits=6)
        Course.objects.create(title="Kompüter Şəbəkələri", code="IT-201", credits=5)
        Course.objects.create(title="Verilənlər Bazası Sistemləri", code="IT-202", credits=5)


# --- Veb Görünüşlər (CBV) ---
class StudentListView(ListView):
    model = Student
    template_name = 'core/student_list.html'
    context_object_name = 'students'

    def get_queryset(self):
        ensure_default_options()
        return Student.objects.select_related('faculty').prefetch_related('courses').order_by('-id')


class StudentDetailView(DetailView):
    model = Student
    template_name = 'core/student_detail.html'
    context_object_name = 'student'


class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'core/student_form.html'
    success_url = reverse_lazy('student_list')
    login_url = 'login'

    def get_context_data(self, **kwargs):
        ensure_default_options()
        context = super().get_context_data(**kwargs)
        context['page_title'] = "Yeni Tələbə Qeydiyyatı (CreateView)"
        context['button_text'] = "Tələbəni Yadda Saxla"
        return context


class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'core/student_form.html'
    success_url = reverse_lazy('student_list')
    login_url = 'login'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = f"Tələbə Məlumatlarını Redaktə Et: {self.object.full_name}"
        context['button_text'] = "Dəyişiklikləri Yenilə"
        return context


class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    template_name = 'core/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
    context_object_name = 'student'
    login_url = 'login'


def feedback_view(request):
    submitted_data = None
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            submitted_data = form.cleaned_data
            form = FeedbackForm()
    else:
        form = FeedbackForm()
    return render(request, 'core/feedback_form.html', {
        'form': form,
        'submitted_data': submitted_data
    })


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('student_list')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('student_list')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# --- REST API Görünüşləri (Django REST Framework) ---
class StudentListCreateAPI(generics.ListCreateAPIView):
    """GET: Bütün tələbələrin JSON siyahısı | POST: Yeni tələbə yaradılması"""
    serializer_class = StudentSerializer

    def get_queryset(self):
        ensure_default_options()
        return Student.objects.select_related('faculty').prefetch_related('courses').order_by('-id')


class StudentRetrieveUpdateDestroyAPI(generics.RetrieveUpdateDestroyAPIView):
    """GET, PUT, PATCH, DELETE: Tək tələbə üzərində əməliyyatlar"""
    queryset = Student.objects.select_related('faculty').prefetch_related('courses').all()
    serializer_class = StudentSerializer


class FacultyListCreateAPI(generics.ListCreateAPIView):
    """GET: Fakültələrin JSON siyahısı | POST: Yeni fakültə yaradılması"""
    serializer_class = FacultySerializer

    def get_queryset(self):
        ensure_default_options()
        return Faculty.objects.all()


class CourseListCreateAPI(generics.ListCreateAPIView):
    """GET: Fənlərin JSON siyahısı | POST: Yeni fənn yaradılması"""
    serializer_class = CourseSerializer

    def get_queryset(self):
        ensure_default_options()
        return Course.objects.all()