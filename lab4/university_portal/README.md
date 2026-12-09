cat << 'EOF' > /Users/yusifismayilov/Django-lab-tasks/lab4/README.md
# Laboratoriya №4: Verilənlər bazası və modellər

## 1. İşin Məqsədi
Bu laboratoriya işində Django ORM vasitəsilə `ForeignKey` və `ManyToManyField` əlaqələrinə malik 3 model (`Faculty`, `Course`, `Student`) yaradılmış, Django Admin panelində qeydiyyatdan keçirilmiş, kompleks ORM sorğuları (`filter`, `exclude`, `order_by`, `annotate`, `select_related`) icra edilmiş və PostgreSQL konfiqurasiyası hazırlanmışdır.

## 2. Layihənin İşə Salınma Təlimatı

1. Virtual mühiti aktivləşdirin:
   ```bash
   source venv/bin/activate