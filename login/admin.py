from django.contrib import admin
from .models import Subject, Examination, Marks, Timetable

admin.site.register(Subject)
admin.site.register(Examination)
admin.site.register(Marks)
admin.site.register(Timetable)
# Register your models here.
