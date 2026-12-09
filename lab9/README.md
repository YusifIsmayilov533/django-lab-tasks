# Laboratoriya №9: Avtomatlaşdırılmış Testləşdirmə (Unit, View və API Testləri)

## 1. İşin Məqsədi
Bu laboratoriya işində Django-nun daxili `TestCase` və Django REST Framework-ün `APITestCase` siniflərindən istifadə edilərək modellər, forma validasiya qaydaları (`clean_gpa`, `clean_message`), autentifikasiya yönləndirmələri (`LoginRequiredMixin`) və REST API endpoint-ləri (`GET`, `POST`, validasiya xətaları) üçün 10 avtomatlaşdırılmış test yazılmışdır.

## 2. Test Paketinin Strukturu

| Test Sinifi | Əhatə Etdiyi Sahə |
| :--- | :--- |
| `ModelAndFormTests` | `Student`, `Faculty`, `Course` əlaqələri və `StudentForm` / `FeedbackForm` validasiyası |
| `ViewAndAuthTests` | HTTP status kodları (`200`, `302`), şablon yoxlanışı və giriş etmiş istifadəçi ilə tələbə yaradılması |
| `StudentAPITests` | `/api/students/` endpoint-i üzrə `GET` (`200 OK`), `POST` (`201 Created`) və səhv GPA (`400 Bad Request`) cavabları |

## 3. Testlərin İcra Təlimatı

1. Virtual mühiti aktivləşdirin:

       source venv/bin/activate

2. Layihə qovluğuna keçin və testləri ətraflı rejimdə başladın:

       cd lab9/university_portal
       python manage.py test -v 2