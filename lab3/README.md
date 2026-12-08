# Laboratoriya №3: Django-da sorğuların idarəedilməsi

Bu işdə ilkin miqrasiyalar icra edilib, `django.db.connection` ilə birbaşa SQL sorğuları yazılıb, `transaction.atomic()` ilə rollback nümayiş etdirilib və `connection.close()` ilə əlaqənin bağlanması yoxlanılıb.

## İşə salma təlimatı
1. `venv\Scripts\activate`
2. `python manage.py migrate`
3. `python manage.py runserver` və brauzerdə `http://127.0.0.1:8000/` ünvanını açın.