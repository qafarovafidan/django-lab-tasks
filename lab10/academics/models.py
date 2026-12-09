from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    credits = models.PositiveIntegerField(default=3)
    faculty = models.ForeignKey(
        Faculty, on_delete=models.CASCADE, related_name="courses"
    )

    def __str__(self):
        return self.title


class Student(models.Model):
    full_name = models.CharField(max_length=150)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    faculty = models.ForeignKey(
        Faculty, on_delete=models.CASCADE, related_name="students"
    )
    courses = models.ManyToManyField(Course, blank=True, related_name="students")

    def __str__(self):
        return self.full_name