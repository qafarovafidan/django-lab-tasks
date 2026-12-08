# Laboratoriya №5 — Views, URL Routing və Templates

## Layihə haqqında
Bu işdə **University Portal** layihəsinin `academics` tətbiqi üçün view məntiqi, URL marşrutlaşdırılması və HTML şablonları qurulub.

* **Mühit:** Python 3.12, Django 6.1.4, SQLite
* **Əsas layihə:** `university_portal`
* **Tətbiq:** `academics` (`Faculty`, `Course`, `Student` modelləri)

## URL marşrutları və View-lar
* `/` — `home_view`: fakültə, fənn və tələbə saylarını, həmçinin fakültələr üzrə statistik icmalı göstərir (`academics/home.html`).
* `/students/` — `student_list_view`: tələbələri GPA üzrə sıralanmış siyahıda göstərir (`academics/student_list.html`).
* `/students/<int:pk>/` — `student_detail_view`: seçilmiş tələbənin məlumatlarını və qeydiyyatda olduğu fənləri göstərir (`academics/student_detail.html`).
* `/courses/` — `course_list_view`: fənləri kredit və fakültə məlumatları ilə birlikdə göstərir (`academics/course_list.html`).
* `/admin/` — Django Admin paneli.

## Şablon quruluşu
* `templates/base.html` — ümumi naviqasiya menyusu və əsas blok (`{% block content %}`).
* `templates/academics/home.html` — ana səhifə şablonu.
* `templates/academics/student_list.html` — tələbələr siyahısı şablonu.
* `templates/academics/student_detail.html` — tələbə ətraflı məlumat şablonu.
* `templates/academics/course_list.html` — fənlər siyahısı şablonu.

## İşə salma qaydası
```powershell
cd lab5
venv\Scripts\activate
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver