# Lab 10 — DRF Filtering, Search, Ordering & API Tests (`academics`)

`academics` tətbiqinin REST API endpoint-lərinə (`faculties`, `courses`, `students`) filtrləmə, axtarış, sıralama, özəl action və avtomatlaşdırılmış testlərin əlavə edilməsi.

## Əlavə edilən funksionallıq
- **Filtrləmə (`django-filter`):** `filterset_fields` ilə `code`, `faculty`, `credits`, `gpa` üzrə filtrləmə
- **Axtarış (`SearchFilter`):** `?search=...` parametri ilə ad, kod, fənn və fakültə üzrə axtarış
- **Sıralama (`OrderingFilter`):** `?ordering=...` parametri ilə artan/azalan sıralama (məsələn, `?ordering=-gpa`)
- **Özəl action (`@action`):** `/api/students/top_students/?min_gpa=3.50`
- **Testlər (`APITestCase`):** `academics/tests.py` faylında səhifələmə, axtarış/filtrləmə, sıralama və `top_students` testləri

## İşə salma və testlər
```bash
python -m pip install django djangorestframework django-filter
py manage.py makemigrations
py manage.py migrate
py manage.py test
py manage.py runserver