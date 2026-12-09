# Django Laboratoriya İşləri (University Portal)

Bu repozitoriyada Python və Django veb proqramlaşdırma kursu üzrə yerinə yetirilmiş 10 laboratoriya işi ardıcıl strukturda saxlanılır.

## Laboratoriya İşlərinin Siyahısı

| № | Qovluq | Mövzu və Əhatə Dairəsi |
| :--- | :--- | :--- |
| 1 | `lab1/` | Layihə mühitinin qurulması, Git/GitHub inteqrasiyası və veb freymvorkların müqayisəsi |
| 2 | `lab2/` | Django layihə strukturu, `Asia/Baku` konfiqurasiyası, HTTP görünüşlər və URL marşrutlaşdırma |
| 3 | `lab3/` | Xam SQL sorğuları (`connection.cursor`), tranzaksiyaların idarə edilməsi (`transaction.atomic`) |
| 4 | `lab4/` | Django ORM modelləri (`Faculty`, `Course`, `Student`), Admin panel, ORM sorğuları və PostgreSQL |
| 5 | `lab5/` | Standart `Form`, `ModelForm`, CSRF qorunması və xüsusi server-tərəfli validasiya (`clean_*`) |
| 6 | `lab6/` | İstifadəçi autentifikasiyası (`register`, `login`, `logout`) və `@login_required` icazələri |
| 7 | `lab7/` | Sinif əsaslı görünüşlər (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`) |
| 8 | `lab8/` | Django REST Framework (`ModelSerializer`, `ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`) |
| 9 | `lab9/` | Avtomatlaşdırılmış Unit, Form, View və REST API testləri (`TestCase`, `APITestCase`) |
| 10 | `lab10/` | İstehsalat mühitinə hazırlıq (`Environment Variables`, `WhiteNoise`, `Gunicorn`, `Dockerfile`, `Procfile`) |

## Ümumi Quraşdırma

```bash
git clone [https://github.com/YusifIsmayilov533/django-lab-tasks.git](https://github.com/YusifIsmayilov533/django-lab-tasks.git)
cd django-lab-tasks
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt