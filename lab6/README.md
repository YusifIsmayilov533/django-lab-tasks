# Laboratoriya №6: İstifadəçilərin Autentifikasiyası və Avtorizasiyası

## 1. İşin Məqsədi
Bu laboratoriya işində Django-nun autentifikasiya sistemi (`django.contrib.auth`) əsasında istifadəçi qeydiyyatı (`UserCreationForm`), sistemə giriş (`AuthenticationForm`, `login`), çıxış (`logout`), şablonlarda `user.is_authenticated` yoxlanışı və qorunan əməliyyatlar üçün `@login_required` dekoratoru tətbiq edilmişdir.

## 2. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin:

       source venv/bin/activate

2. Layihə qovluğuna keçin, miqrasiyaları tətbiq edin və serveri başladın:

       cd lab6/university_portal
       python manage.py migrate
       python manage.py runserver

3. Brauzerdə `http://127.0.0.1:8000/` ünvanına keçərək qeydiyyat (`/register/`), giriş (`/login/`) və qorunan tələbə əlavə etmə (`/students/add/`) bölmələrini yoxlayın.