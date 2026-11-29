from django.contrib import admin
from .models import Teacher, Assignment


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        "Teacher_id",
        "First_name",
        "Last_name",
        "Gender",
        "Phone",
        "Email",
        "user",
        "admission_date",
    )
    search_fields = (
        "Teacher_id",
        "First_name",
        "Last_name",
        "Email",
        "Phone",
    )
    list_filter = ("Gender", "admission_date")
    readonly_fields = ("Teacher_id", "admission_date")

admin.site.register(Assignment)