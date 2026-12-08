# Laboratoriya №6 — ModelForms, POST Sorğuları və Məlumat Əlavəetmə

## Layihə haqqında
Bu işdə **University Portal** layihəsinin `academics` tətbiqinə brauzer üzərindən yeni tələbə və fənn əlavə etmək üçün `ModelForm` sinifləri, `POST`/`GET` sorğu emalı, `redirect` yönləndirmələri və form şablonları əlavə olunub.

* **Mühit:** Python 3.12, Django 6.1.4, SQLite
* **Əsas layihə:** `university_portal`
* **Tətbiq:** `academics` (`Faculty`, `Course`, `Student` modelləri, `StudentForm`, `CourseForm`)

## Yeni marşrutlar və View-lar
* `/students/add/` — `student_create_view`: `StudentForm` ilə `GET` zamanı boş formanı göstərir, `POST` zamanı məlumatı yoxlayıb bazada saxlayır və tələbənin səhifəsinə yönləndirir.
* `/courses/add/` — `course_create_view`: `CourseForm` ilə yeni fənn yaradır və `POST` uğurlu olduqda `/courses/` səhifəsinə yönləndirir.

## Şablonlar
* `templates/academics/student_form.html` (`{% csrf_token %}`, `{{ form.as_p }}`)
* `templates/academics/course_form.html` (`{% csrf_token %}`, `{{ form.as_p }}`)

## İşə salma qaydası
```powershell
cd lab6
venv\Scripts\activate
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver