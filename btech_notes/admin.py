from django.contrib import admin
from .models import Department, Semester, Subject, Note

admin.site.register(Department)
admin.site.register(Semester)
admin.site.register(Subject)
admin.site.register(Note)