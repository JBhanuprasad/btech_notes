from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.student_login, name='student_login'),
    path('logout/', views.student_logout, name='student_logout'),
    path('', views.semester_list, name='semester_list'),
    path('<slug:department_slug>/', views.department_semesters, name='department_semesters'),
    path('semester/<int:sem_id>/', views.subject_list, name='subject_list'),
    path('subject/<int:sub_id>/', views.subject_notes, name='subject_notes'),
]
