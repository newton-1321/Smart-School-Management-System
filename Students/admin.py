from django.contrib import admin
from .models import Student, Attendance


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "Student_id",
        "First_name",
        "Last_name",
        "Gender",
        "Phone",
        "Email",
        "user",
        "admission_date",
    )
    search_fields = (
        "Student_id",
        "First_name",
        "Last_name",
        "Email",
        "Phone",
    )
    list_filter = ("Gender", "admission_date")
    readonly_fields = ("Student_id", "admission_date")

admin.site.register(Attendance)