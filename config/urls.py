from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from core import views
from core.forms import EmailAuthenticationForm

urlpatterns = [
    path('admin/', admin.site.urls),
    path('notes-app/', include('notes.urls')),
    path('', views.home, name='home'),
    path('notes/', views.semester_notes, name='semester_notes'),
    path(
        'notes/semester/<int:semester_id>/',
        views.semester_subjects,
        name='semester_subjects',
    ),
    path(
        'notes/subject/<int:subject_id>/',
        views.subject_units,
        name='subject_units',
    ),
    path('notes/unit/<int:unit_id>/', views.unit_topics, name='unit_topics'),
    path('notes/upload/', views.study_material_upload, name='study_material_upload'),
    path(
        'notes/<int:note_id>/view/',
        views.view_study_material,
        name='view_study_material',
    ),
    path(
        'notes/<int:note_id>/download/',
        views.download_study_material,
        name='download_study_material',
    ),
    path('student-details/', views.student_details, name='student_details_page'),
    path('students/', views.student_details, name='student_details'),
    path('student-notes/', views.student_notes, name='student_notes'),
    path('employees/add/', views.employee_form, name='employee_form'),
    path(
        'login/',
        LoginView.as_view(
            authentication_form=EmailAuthenticationForm,
            template_name='core/login.html',
        ),
        name='login',
    ),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('colleges/add/', views.college_form, name='college_form'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
    