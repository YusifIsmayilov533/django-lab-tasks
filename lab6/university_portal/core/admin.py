from django.contrib import admin
from .models import Faculty, Course, Student


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'dean_name')
    search_fields = ('code', 'name')


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'credits')
    search_fields = ('code', 'title')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'full_name', 'faculty', 'gpa', 'is_active')
    list_filter = ('faculty', 'is_active')
    search_fields = ('full_name', 'student_id')
    filter_horizontal = ('courses',)
# Register your models here.
