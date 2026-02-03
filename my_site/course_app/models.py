from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import URLField
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    ROLE_CHOICES = (
        ('student', 'student'),
        ('teacher', 'teacher'),
        ('administrator', 'administrator'),
    )
    role = models.CharField(max_length=25, choices=ROLE_CHOICES)
    full_name = models.CharField(max_length=120)
    profile_picture = models.ImageField(upload_to='avatar', null=True, blank=True)
    bio_teacher = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.first_name}'


class Category(models.Model):
    category_name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.category_name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    subcategory_name = models.CharField(max_length=64)

    def __str__(self):
        return self.subcategory_name


class Course(models.Model):
    course_name = models.CharField(max_length=54)
    description = models.TextField()
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='courses')
    LEVEL_CHOICES = (
        ('Beginner', 'Beginner'),
        ('elementary', 'elementary'),
        ('Intermediate', 'Intermediate'),
        ('upper-intermediate', 'upper-intermediate'),
        ('Advanced', 'Advanced'),
    )
    level = models.CharField(max_length=25, choices=LEVEL_CHOICES, default='Beginner')
    price = models.PositiveSmallIntegerField()
    created_by = models.URLField(null=True, blank=True)
    created_at = models.DateField(auto_now_add=True)
    update_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.course_name


class Lesson(models.Model):
    lesson_title = models.CharField(max_length=150)
    image = models.ImageField(upload_to='lesson_image/', null=True, blank=True)
    video_url = URLField(null=True, blank=True)
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')

    def __str__(self):
        return self.lesson_title


class Assignment(models.Model):
    as_title = models.CharField(max_length=150)
    description = models.TextField()
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='assignments')
    duo_date = models.DateTimeField(verbose_name='deadline')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')

    def __str__(self):
        return self.as_title


class Exam(models.Model):
    exam_title = models.CharField(max_length=150)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams')

    def __str__(self):
        return self.exam_title


class Questions(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='questions')
    question_name = models.CharField(max_length=64)
    score = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)

    def __str__(self):
        return self.question_name


class Option(models.Model):
    question = models.ForeignKey(Questions, on_delete=models.CASCADE, related_name='options')
    option_name = models.CharField(max_length=64)
    option_type = models.BooleanField()

    def __str__(self):
        return self.option_name


class Certificate(models.Model):
    student = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='certificates')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='certificates')
    issued_at = models.DateField()
    certificate_url = models.FileField()


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.rating}'
