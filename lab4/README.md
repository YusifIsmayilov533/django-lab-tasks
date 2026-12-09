# Laboratoriya №4: Verilənlər bazası və modellər

## 1. İşin Məqsədi
Bu laboratoriya işində Django ORM vasitəsilə `ForeignKey` və `ManyToManyField` əlaqələrinə malik 3 model (`Faculty`, `Course`, `Student`) yaradılmış, Django Admin panelində qeydiyyatdan keçirilmiş, kompleks ORM sorğuları (`filter`, `exclude`, `order_by`, `annotate`, `select_related`) icra edilmiş və PostgreSQL konfiqurasiyası hazırlanmışdır.

## 2. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin:

       source venv/bin/activate

2. Layihə qovluğuna keçin və miqrasiyaları tətbiq edin:

       cd lab4/university_portal
       python manage.py migrate

3. ORM sorğuları skriptini icra edin:

       python orm_queries.py

4. Admin panelə daxil olmaq üçün superuser yaradın və serveri başladın:

       python manage.py createsuperuser
       python manage.py runserver

   *(Brauzerdə: `http://127.0.0.1:8000/admin/`)*

---

## 3. SQLite və PostgreSQL Arasındakı Əsas Fərqlər

| Meyar | SQLite | PostgreSQL (`psycopg2`) |
| :--- | :--- | :--- |
| **Arxitektura** | Server-siz (serverless), bütün baza tək bir lokal faylda (`db.sqlite3`) saxlanılır. | Müştəri-server (client-server) arxitekturalı güclü RDBMS sistemidir. |
| **Paralel Yazma (Concurrency)** | Eyni anda yalnız bir yazma əməliyyatını icra edir (baza faylı kilidlənir). | MVCC (Multi-Version Concurrency Control) sayəsində minlərlə paralel yazma/oxuma sorğusunu problemsiz emal edir. |
| **Məlumat Tipləri və İmkanlar** | Məhdud məlumat tipləri (JSON, Array, massiv sorğular zəifdir). | Zəngin tiplər (`JSONB`, `Array`, `UUID`, `PostGIS` coğrafi məlumatlar, tam mətn axtarışı). |
| **İstifadə Sahəsi** | Lokal inkişaf (development), prototiplər, kiçik tətbiqlər. | Yüksək yüklü istehsalat (production) sistemləri, korporativ və maliyyə platformaları. |
