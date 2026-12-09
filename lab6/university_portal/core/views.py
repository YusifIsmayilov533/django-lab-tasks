from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Student, Faculty, Course
from .forms import StudentForm, FeedbackForm, RegisterForm


def ensure_default_options():
    if not Faculty.objects.exists():
        Faculty.objects.create(name="İnformasiya Texnologiyaları", code="IT", dean_name="Prof. Rəşad Əliyev")
        Faculty.objects.create(name="İqtisadiyyat və İdarəetmə", code="ECON", dean_name="Dos. Leyla Kərimova")
    if not Course.objects.exists():
        Course.objects.create(title="Müasir Proqramlaşdırma (Django)", code="IT-204", credits=6)
        Course.objects.create(title="Kompüter Şəbəkələri", code="IT-201", credits=5)
        Course.objects.create(title="Verilənlər Bazası Sistemləri", code="IT-202", credits=5)


def student_list(request):
    ensure_default_options()
    students = Student.objects.select_related('faculty').prefetch_related('courses').order_by('-id')
    return render(request, 'core/student_list.html', {'students': students})


@login_required(login_url='login')
def add_student(request):
    ensure_default_options()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'core/student_form.html', {'form': form})


@login_required(login_url='login')
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')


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