from django.db import models


class Faculty(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Faculties"

    def __str__(self):
        return f"{self.name} ({self.code})"


class Course(models.Model):
    title = models.CharField(max_length=200)
    credits = models.PositiveSmallIntegerField(default=3)
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="courses",
    )

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class Student(models.Model):
    full_name = models.CharField(max_length=150)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    faculty = models.ForeignKey(
        Faculty,
        on_delete=models.CASCADE,
        related_name="students",
    )
    courses = models.ManyToManyField(
        Course,
        related_name="students",
        blank=True,
    )

    class Meta:
        ordering = ["-gpa", "full_name"]

    def __str__(self):
        return f"{self.full_name} ({self.gpa})"