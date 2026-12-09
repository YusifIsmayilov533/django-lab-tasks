import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'university_portal.settings')
django.setup()

from django.db.models import Count, Avg
from core.models import Faculty, Course, Student


def seed_initial_data():
    if Faculty.objects.exists():
        return

    it_fac = Faculty.objects.create(
        name="İnformasiya Texnologiyaları",
        code="IT",
        dean_name="Prof. Rəşad Əliyev"
    )
    econ_fac = Faculty.objects.create(
        name="İqtisadiyyat və İdarəetmə",
        code="ECON",
        dean_name="Dos. Leyla Kərimova"
    )

    c_django = Course.objects.create(title="Müasir Proqramlaşdırma (Django)", code="IT-204", credits=6)
    c_net = Course.objects.create(title="Kompüter Şəbəkələri", code="IT-201", credits=5)
    c_db = Course.objects.create(title="Verilənlər Bazası Sistemləri", code="IT-202", credits=5)

    s1 = Student.objects.create(full_name="Yusif İsmayılov", student_id="AZ202601", gpa=85.50, is_active=True, faculty=it_fac)
    s1.courses.add(c_django, c_net, c_db)

    s2 = Student.objects.create(full_name="Əli Məmmədov", student_id="AZ202602", gpa=91.20, is_active=True, faculty=it_fac)
    s2.courses.add(c_django, c_db)

    s3 = Student.objects.create(full_name="Aysel Həsənova", student_id="AZ202603", gpa=74.00, is_active=True, faculty=econ_fac)
    s3.courses.add(c_db)

    s4 = Student.objects.create(full_name="Kamran Vəliyev", student_id="AZ202604", gpa=65.40, is_active=False, faculty=it_fac)
    s4.courses.add(c_net)


def run_orm_queries():
    seed_initial_data()

    print("\n--- 1. FILTER: GPA balı 80-dən yuxarı olan tələbələr ---")
    for st in Student.objects.filter(gpa__gte=80):
        print(f"• {st.full_name} — GPA: {st.gpa}")

    print("\n--- 2. EXCLUDE: Aktiv olmayan (is_active=False) tələbələri istisna et ---")
    for st in Student.objects.exclude(is_active=False):
        print(f"• {st.full_name} (Status: Aktiv)")

    print("\n--- 3. ORDER_BY: Tələbələrin GPA üzrə azalan sıra ilə düzülüşü ---")
    for st in Student.objects.order_by('-gpa'):
        print(f"• {st.full_name}: {st.gpa}")

    print("\n--- 4. SELECT_RELATED: Tələbə və fakültə məlumatlarının tək SQL sorğusu ilə alınması ---")
    for st in Student.objects.select_related('faculty').all():
        print(f"• {st.full_name} -> Fakültə: {st.faculty.name} (Dekan: {st.faculty.dean_name})")

    print("\n--- 5. ANNOTATE: Hər fakültə üzrə tələbə sayı və orta GPA hesablanması ---")
    faculty_stats = Faculty.objects.annotate(
        total_students=Count('students'),
        average_gpa=Avg('students__gpa')
    )
    for fac in faculty_stats:
        avg_val = f"{fac.average_gpa:.2f}" if fac.average_gpa else "0.00"
        print(f"• {fac.name}: {fac.total_students} tələbə | Orta GPA: {avg_val}")


if __name__ == "__main__":
    run_orm_queries()
