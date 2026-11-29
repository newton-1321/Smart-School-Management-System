from django.db import models
from django.contrib.auth.models import AbstractUser
from Teachers.models import Teacher
from Students.models import Student

class User(AbstractUser):
    ROLE_CHOICE = [('admin', "ADMIN"), ('student', "STUDENT"), ("teacher", "TEACHER")]
    role = models.CharField(max_length=10,  choices =ROLE_CHOICE, default = "student")

class Subject(models.Model):
    Subject_name = models.CharField(max_length=100, unique=True)

    Subject_code = models.CharField(
        max_length=20,
        unique=True
    )

    Teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subjects'
    )

    Description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.Subject_name

class Examination(models.Model):

    EXAM_TYPE_CHOICES = [
        ('Periodic Test', 'Periodic Test'),
        ('Half Yearly', 'Half Yearly'),
        ('Final', 'Final'),
        ('Practical', 'Practical'),
    ]

    Exam_name = models.CharField(max_length=100)

    Exam_type = models.CharField(
        max_length=20,
        choices=EXAM_TYPE_CHOICES
    )

    Start_date = models.DateField()

    End_date = models.DateField()

    Description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.Exam_name

class Marks(models.Model):

    Student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='marks'
    )

    Subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='subject_marks'
    )

    Examination = models.ForeignKey(
        Examination,
        on_delete=models.CASCADE,
        related_name='exam_marks'
    )

    Obtained_marks = models.PositiveIntegerField()

    Total_marks = models.PositiveIntegerField()

    Remarks = models.TextField(
        blank=True,
        null=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['Student', 'Subject', 'Examination'],
                name='unique_student_subject_exam_marks'
            )
        ]

    def __str__(self):
        return f"{self.Student} - {self.Subject} - {self.Obtained_marks}"

class Timetable(models.Model):

    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
    ]

    Class_name = models.CharField(max_length=20)

    Section_name = models.CharField(
        max_length=10,
        blank=True,
        null=True
    )

    Subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='timetable_entries'
    )

    Teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='timetable_entries'
    )

    Day = models.CharField(
        max_length=10,
        choices=DAY_CHOICES
    )

    Start_time = models.TimeField()

    End_time = models.TimeField()

    Room_number = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.Class_name} - {self.Subject} - {self.Day}"