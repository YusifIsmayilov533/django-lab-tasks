from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=150, verbose_name="Fakültə adı")
    code = models.CharField(max_length=20, unique=True, verbose_name="Fakültə kodu")
    dean_name = models.CharField(max_length=120, verbose_name="Dekan")

    class Meta:
        verbose_name = "Fakültə"
        verbose_name_plural = "Fakültələr"

    def __str__(self):
        return f"{self.code} - {self.name}"


class Course(models.Model):
    title = models.CharField(max_length=150, verbose_name="Fənnin adı")
    code = models.CharField(max_length=20, unique=True, verbose_name="Fənn kodu")
    credits = models.PositiveIntegerField(default=5, verbose_name="Kredit sayı")

    class Meta:
        verbose_name = "Fənn"
        verbose_name_plural = "Fənlər"

    def __str__(self):
        return f"{self.code}: {self.title} ({self.credits} kredit)"


class Student(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="Ad və Soyad")
    student_id = models.CharField(max_length=20, unique=True, verbose_name="Tələbə bileti №")
    gpa = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Orta bal (GPA)")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv status")
    # One-to-Many (Bir fakültənin çoxlu tələbəsi ola bilər)
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="students",
        verbose_name="Fakültə"
    )
    # Many-to-Many (Bir tələbə çoxlu fənn seçə bilər, bir fənni çoxlu tələbə oxuya bilər)
    courses = models.ManyToManyField(
        Course,
        related_name="students",
        blank=True,
        verbose_name="Seçilmiş fənlər"
    )

    class Meta:
        verbose_name = "Tələbə"
        verbose_name_plural = "Tələbələr"

    def __str__(self):
        return f"{self.full_name} ({self.student_id})"