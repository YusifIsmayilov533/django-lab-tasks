# Laboratoriya №8: Django REST Framework (DRF) ilə RESTful API

## 1. İşin Məqsədi
Bu laboratoriya işində `djangorestframework` kitabxanası quraşdırılmış, `Faculty`, `Course` və `Student` modelləri üçün `ModelSerializer` sinifləri yazılmış, validasiya (`validate_gpa`) əlavə edilmiş və JSON formatında tam CRUD əməliyyatlarını dəstəkləyən REST API endpoint-ləri (`ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`) qurulmuşdur.

## 2. Əsas API Endpoint-lər

| Metod | Ünvan (Endpoint) | Təsviri |
| :--- | :--- | :--- |
| `GET`, `POST` | `/api/students/` | Bütün tələbələrin JSON siyahısını qaytarır və ya yeni tələbə yaradır |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/students/<id>/` | Konkret tələbənin məlumatlarını oxuyur, yeniləyir və ya silir |
| `GET`, `POST` | `/api/faculties/` | Fakültələrin JSON siyahısı və yeni fakültə əlavə edilməsi |
| `GET`, `POST` | `/api/courses/` | Fənlərin JSON siyahısı və yeni fənn əlavə edilməsi |

## 3. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin və asılılıqları quraşdırın:

       source venv/bin/activate
       pip install -r requirements.txt

2. Layihə qovluğuna keçin, miqrasiyaları tətbiq edin və serveri başladın:

       cd lab8/university_portal
       python manage.py migrate
       python manage.py runserver

3. Brauzerdə `http://127.0.0.1:8000/api/students/` ünvanını açaraq DRF Browsable API üzərindən sorğuları test edin.