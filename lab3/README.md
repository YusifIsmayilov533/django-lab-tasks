# Laboratoriya №3: Django-da sorğuların idarəedilməsi

## 1. İşin Məqsədi
Bu laboratoriya işində verilənlər bazası miqrasiyaları icra edilmiş, `django.db.connection` modulu vasitəsilə birbaşa SQL sorğuları yazılmış, `django.db.transaction.atomic()` bloku ilə tranzaksiya nəzarəti (commit və rollback ssenariləri) tətbiq edilmiş və `connection.close()` metodu ilə əlaqənin bağlanması nümayiş etdirilmişdir.

## 2. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin:
   ```bash
   source venv/bin/activate