
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.utils import timezone
from django.conf import settings



def generate_teacher_id():
    year = timezone.now().year
    prefix = f'TH-{year}'

    last_user = Teacher.objects.filter(Teacher_id__startswith=f'{prefix}-').order_by('-Teacher_id').first()
    if last_user:
        try:
            last_num = int(last_user.Teacher_id.split("-")[-1])
        except ValueError:
            last_num = 0
        next_num = last_num + 1
    else:
        next_num = 1
    return f"{prefix}-{next_num:04d}"


        
class Teacher(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = 'teacher',
        blank = True,
        null = True
    )
    Teacher_id = models.CharField(max_length=20, unique=True, blank=True, null=True)
    Email =  models.EmailField(blank=True, null=True)
    GENDERCHOICE = [('male', 'MALE'), ('female', 'FEMALE')]
    Gender = models.CharField(max_length=10, choices=GENDERCHOICE,)
    Phone = models.CharField(max_length=10)
    First_name = models.CharField(max_length=30)
    Last_name = models.CharField(max_length=30)
    admission_date = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):

        if not self.Teacher_id:
            self.Teacher_id= generate_teacher_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.Teacher_id} - {self.First_name} {self.Last_name}".strip()


class Assignment(models.Model):

    Title = models.CharField(max_length=150)

    Description = models.TextField()

    Subject = models.ForeignKey(
        'login.Subject',
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    Teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    Class_name = models.CharField(max_length=20)

    Section_name = models.CharField(
        max_length=10,
        blank=True,
        null=True
    )

    Assigned_date = models.DateField(auto_now_add=True)

    Due_date = models.DateField()

    def __str__(self):
        return self.Title