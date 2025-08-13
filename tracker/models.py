
from django.db import models

class Instructor(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)  # not empty at DB-level
    description = models.TextField(blank=True)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name='courses')
    lessons_count = models.PositiveIntegerField(default=0)  # used to compute total_lessons
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
