# Lab 9 — Django REST Framework (`academics`)

`academics` tətbiqi üçün Django REST Framework (DRF) əsasında REST API yaradılması.

## Əhatə dairəsi
- **Modellər:** `Faculty`, `Course`, `Student`
- **Serializers:** `FacultySerializer`, `CourseSerializer`, `StudentSerializer` (`ModelSerializer`)
- **ViewSets və Router:** `DefaultRouter` vasitəsilə `/api/faculties/`, `/api/courses/` və `/api/students/` endpoint-ləri
- **Parametrlər:** `IsAuthenticatedOrReadOnly` icazəsi və `PageNumberPagination` (`PAGE_SIZE = 5`)

## İşə salma
```bash
python -m pip install djangorestframework
py manage.py migrate
py manage.py runserver