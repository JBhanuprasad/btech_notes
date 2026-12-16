from django.contrib import admin
from .models import (
    College,
    Employee,
    Semester,
    Student,
    Subject,
    SubjectNote,
    Topic,
    Unit,
)


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ("semester_number", "semester_name")
    ordering = ("semester_number",)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("subject_code", "subject_name", "semester")
    search_fields = ("subject_code", "subject_name")
    list_filter = ("semester",)


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ("unit_number", "unit_name", "subject")
    search_fields = ("unit_name", "subject__subject_name")
    list_filter = ("subject__semester",)


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("topic_name", "unit")
    search_fields = ("topic_name", "unit__unit_name")
    list_filter = ("unit__subject__semester",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "roll_number",
        "email",
        "department",
        "graduation_year",
    )
    search_fields = ("full_name", "roll_number", "email")
    list_filter = ("department", "graduation_year")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("employee_id", "full_name", "email", "department", "job_title")
    search_fields = ("employee_id", "full_name", "email")
    list_filter = ("department",)


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ("college_name", "college_code", "email", "college_type")
    search_fields = ("college_name", "college_code", "email")
    list_filter = ("college_type",)


@admin.register(SubjectNote)
class SubjectNoteAdmin(admin.ModelAdmin):
    list_display = ("title", "display_subject", "unit", "uploaded_at")
    search_fields = ("title", "legacy_subject", "subject__subject_name")
    list_filter = ("semester", "subject", "unit")