from django.db import models
from django.utils.text import slugify
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now=True)
    class Meta:
          verbose_name_plural = "Departments"
          ordering = ["name"]
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    def __str__(self):
        return self.name
class Student(models.Model):
    ACTIVE = "active"
    GRADUATED = "graduated"
    SUSPENDED = "suspended"
    STATUS_CHOICES = [
        (ACTIVE, "Active"),
        (GRADUATED, "Graduated"),
        (SUSPENDED, "Suspended"),
    ]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=ACTIVE
    )
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name_plural = "Students"
        ordering = ["last_name", "first_name"]
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="courses"
    )
    students = models.ManyToManyField(
        Student,
        related_name="courses",
        blank=True
    )
    created_date = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name_plural = "Courses"
        ordering = ["name"]
    def __str__(self):
        return self.name
    