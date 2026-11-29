from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.utils import timezone
from django.conf import settings

def generate_student_id():
    year = timezone.now().year
    prefix = f'ST-{year}'

    last_user = Student.objects.filter(Student_id__startswith=f'{prefix}-').order_by('-Student_id').first()
    if last_user:
        try:
            last_num = int(last_user.Student_id.split("-")[-1])
        except ValueError:
            last_num = 0
        next_num = last_num + 1
    else:
        next_num = 1
    return f"{prefix}-{next_num:04d}"


        
class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student",
        blank=True,
        null=True,
    )
    Student_id = models.CharField(max_length=20, unique=True, blank=True, null=True)
    Email = models.EmailField(blank=True, null=True)
    GENDERCHOICE = [("male", "MALE"), ("female", "FEMALE")]
    Gender = models.CharField(max_length=10, choices=GENDERCHOICE)
    Phone = models.CharField(max_length=10)
    Father_name = models.CharField(max_length=50)
    Mother_name = models.CharField(max_length=50)
    First_name = models.CharField(max_length=30)
    Last_name = models.CharField(max_length=30)
    admission_date = models.DateField(auto_now_add=True)
    Subject = models.ManyToManyField(
        'login.Subject',
        blank=True,
        related_name='students'
    )

    def save(self, *args, **kwargs):
        if not self.Student_id:
            self.Student_id = generate_student_id()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.Student_id} - {self.First_name} {self.Last_name}".strip()

class Attendance(models.Model):

    ATTENDANCE_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Leave', 'Leave'),
    ]

    Student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    Date = models.DateField()

    Status = models.CharField(
        max_length=10,
        choices=ATTENDANCE_CHOICES
    )

    Remarks = models.TextField(
        blank=True,
        null=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['Student', 'Date'],
                name='unique_student_attendance_per_day'
            )
        ]

    def __str__(self):
        return f"{self.Student} - {self.Date} - {self.Status}"