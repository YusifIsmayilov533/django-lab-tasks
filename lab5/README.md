# Laboratoriya №5: Django-da Formalar və Məlumatların Validasiyası

## 1. İşin Məqsədi
Bu laboratoriya işində Django-da həm standart `forms.Form` (`FeedbackForm`), həm də modelə bağlı `forms.ModelForm` (`StudentForm`) sinifləri yaradılmış, CSRF qorunması (`{% csrf_token %}`), şablon miraslanması (`base.html`) və server-tərəfli xüsusi validasiya metodları (`clean_gpa`, `clean_message`) tətbiq edilmişdir.

## 2. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin:

       source venv/bin/activate

2. Layihə qovluğuna keçin, miqrasiyaları tətbiq edin və serveri başladın:

       cd lab5/university_portal
       python manage.py migrate
       python manage.py runserver

3. Brauzerdə `http://127.0.0.1:8000/` ünvanına keçərək tələbə qeydiyyatı (`/students/add/`) və müraciət formalarını (`/feedback/`) yoxlayın.