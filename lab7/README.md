# Laboratoriya №7: Sinif Əsaslı Görünüşlər (Class-Based Views — CBV)

## 1. İşin Məqsədi
Bu laboratoriya işində Django-nun Generic Class-Based Views mexanizmi (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`) və `LoginRequiredMixin` tətbiq edilərək tələbə qeydiyyat sistemi üçün tam CRUD (Create, Read, Update, Delete) arxitekturası qurulmuşdur.

## 2. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin:

       source venv/bin/activate

2. Layihə qovluğuna keçin, miqrasiyaları tətbiq edin və serveri başladın:

       cd lab7/university_portal
       python manage.py migrate
       python manage.py runserver

3. Brauzerdə `http://127.0.0.1:8000/` ünvanına keçərək siyahı (`ListView`), detal (`DetailView`), əlavə etmə (`CreateView`), redaktə (`UpdateView`) və silmə (`DeleteView`) əməliyyatlarını yoxlayın.