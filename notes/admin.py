
from django.contrib import admin

from .models import AcademicYear, Course, Semester, StudyMaterial, Subject, Topic, Unit


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("course_name", "branch_name")
    search_fields = ("course_name", "branch_name")


class SemesterInline(admin.TabularInline):
    model = Semester
    fields = ("semester_code", "semester_number", "semester_name")
    extra = 2
    min_num = 2
    max_num = 2
    validate_min = True
    validate_max = True
    can_delete = False


@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ("course", "year_number", "year_name")
    list_filter = ("course", "year_number")
    inlines = [SemesterInline]


admin.site.register([Subject, Unit, Topic, StudyMaterial])
