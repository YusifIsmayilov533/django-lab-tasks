# Laboratoriya №10: Layihənin İstehsalat Mühitinə Hazırlanması (Deployment)

## 1. İşin Məqsədi
Bu yekun laboratoriya işində `University Portal` layihəsi istehsalat (production) mühitinə hazırlanmışdır: məxfi açarlar və rejim parametrləri mühit dəyişənlərinə (`os.environ`) keçirilmiş, `WhiteNoise` vasitəsilə statik fayllar (`collectstatic`) konfiqurasiya edilmiş, `Gunicorn` WSGI serveri üçün `Procfile` və konteynerləşdirmə üçün `Dockerfile` yaradılmışdır.

## 2. İstehsalat Mühitində İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin və paketləri quraşdırın:

       source venv/bin/activate
       pip install -r requirements.txt

2. Mühit dəyişənlərini təyin edin və statik faylları toplayın:

       cd lab10/university_portal
       export DJANGO_DEBUG=False
       export DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
       python manage.py migrate
       python manage.py collectstatic --noinput

3. Layihəni `Gunicorn` WSGI serveri ilə başladın:

       gunicorn university_portal.wsgi:application --bind 127.0.0.1:8000