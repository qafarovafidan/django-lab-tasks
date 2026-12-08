# Laboratoriya №7 — Məlumatların Redaktə Edilməsi, Silinməsi və Axtarış/Filtrləmə

## Layihə haqqında
Bu işdə **University Portal** layihəsinin `academics` tətbiqinə mövcud tələbə qeydlərinin redaktə olunması (`Update`), təhlükəsiz təsdiq ilə silinməsi (`Delete`) və ad/fakültə üzrə axtarış (`GET` sorğusu) funksionallıqları əlavə edilib.

* **Mühit:** Python 3.12, Django 6.1.4, SQLite
* **Əsas layihə:** `university_portal`
* **Tətbiq:** `academics` (`Faculty`, `Course`, `Student` modelləri, `StudentForm`, `CourseForm`)

## Yeni və yenilənmiş marşrutlar
* `/students/` (`student_list_view`) — `q` parametri ilə tələbə adı və ya fakültə adı üzrə axtarış (`Q` obyektləri və `icontains` ilə).
* `/students/<int:pk>/edit/` (`student_update_view`) — `StudentForm(request.POST, instance=student)` vasitəsilə mövcud tələbənin məlumatlarını yeniləyir və detallı səhifəyə yönləndirir.
* `/students/<int:pk>/delete/` (`student_delete_view`) — `GET` zamanı təsdiq səhifəsini göstərir, `POST` zamanı qeydi silib `/students/` səhifəsinə yönləndirir.

## Şablonlar
* `templates/academics/student_list.html` — axtarış forması (`method="get"`) və hər tələbə üçün **Bax**, **Redaktə**, **Sil** keçidləri.
* `templates/academics/student_form.html` — həm yeni tələbə yaratma (`create`), həm də redaktə (`update`) rejimlərini dəstəkləyən forma.
* `templates/academics/student_confirm_delete.html` — silmə əməliyyatını `POST` və `{% csrf_token %}` ilə təsdiqləyən səhifə.

## İşə salma qaydası
```powershell
cd lab7
venv\Scripts\activate
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver