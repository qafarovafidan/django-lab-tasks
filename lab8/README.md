# Laboratoriya №8 — İstifadəçi Autentifikasiyası, Qeydiyyat və Giriş Müdafiəsi

## Layihə haqqında
Bu işdə **University Portal** layihəsinin `academics` tətbiqinə istifadəçi qeydiyyatı (`register`), giriş/çıxış (`login` / `logout`), menyuda istifadəçi statusunun göstərilməsi və məlumat dəyişdirmə səhifələri üçün `@login_required` müdafiəsi əlavə olunub.

* **Mühit:** Python 3.12, Django 6.1.4, SQLite
* **Əsas layihə:** `university_portal`
* **Tətbiq:** `academics` (`Faculty`, `Course`, `Student` modelləri, `StudentForm`, `CourseForm`, `RegisterForm`)

## Yeni marşrutlar və View-lar
* `/register/` (`register_view`) — `RegisterForm` (`UserCreationForm`) vasitəsilə yeni istifadəçi yaradır və avtomatik daxil edir.
* `/login/` (`login_view`) — `AuthenticationForm` ilə giriş edir və uğurlu olduqda `next` ünvanına və ya `LOGIN_REDIRECT_URL` səhifəsinə yönləndirir.
* `/logout/` (`logout_view`) — `POST` sorğusu ilə istifadəçini sistemdən çıxarır və `LOGOUT_REDIRECT_URL` ünvanına yönləndirir.
* `@login_required` qorunan view-lar: `student_create_view`, `student_update_view`, `student_delete_view`, `course_create_view`.

## Şablonlar və menyu
* `templates/academics/login.html` — giriş forması (`{% csrf_token %}`, `{{ form.as_p }}`) və qeydiyyat keçidi.
* `templates/academics/register.html` — qeydiyyat forması (`{% csrf_token %}`, `{{ form.as_p }}`) və giriş keçidi.
* `templates/base.html` — `request.user.is_authenticated` əsasında istifadəçi adı + **Çıxış** düyməsi və ya **Daxil ol / Qeydiyyat** keçidləri.

## İşə salma qaydası
```powershell
cd lab8
venv\Scripts\activate
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver