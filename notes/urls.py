from django.urls import path

from . import views


urlpatterns = [
    path("", views.notes_dashboard, name="notes_dashboard"),
    path(
        "semester/<int:semester_id>/",
        views.semester_subjects,
        name="notes_semester_subjects",
    ),
    path(
        "subject/<int:subject_id>/units/",
        views.subject_units,
        name="notes_subject_units",
    ),
    path(
        "unit/<int:unit_id>/topics/",
        views.unit_topics,
        name="notes_unit_topics",
    ),
    path(
        "subject/<int:subject_id>/",
        views.student_notes,
        name="notes_student_notes",
    ),
    path("upload/", views.upload_notes, name="notes_upload"),
    path("download/<int:note_id>/", views.download_notes, name="notes_download"),
    path("search/", views.search_notes, name="notes_search"),
]
