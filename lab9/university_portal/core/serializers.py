from rest_framework import serializers
from .models import Faculty, Course, Student


class FacultySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = ['id', 'name', 'code', 'dean_name']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'code', 'credits']


class StudentSerializer(serializers.ModelSerializer):
    faculty_name = serializers.CharField(source='faculty.name', read_only=True)

    class Meta:
        model = Student
        fields = [
            'id',
            'full_name',
            'student_id',
            'gpa',
            'is_active',
            'faculty',
            'faculty_name',
            'courses',
        ]

    def validate_gpa(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("GPA balı 0 ilə 100 arasında olmalıdır.")
        return value