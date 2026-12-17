from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Department, Semester, Subject


def student_login(request):
    error = None
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_obj = User.objects.filter(email=email).first()
        if user_obj:
            user = authenticate(request, username=user_obj.username, password=password)
            if user is not None:
                login(request, user)
                return redirect('semester_list')
        error = "Invalid Email Id or Password"
    return render(request, 'btech_notes/student_login.html', {'error': error})

def student_logout(request):
    logout(request)
    return redirect('student_login')

@login_required(login_url='student_login')
def semester_list(request):
    departments = Department.objects.all()
    return render(request, 'btech_notes/department_list.html', {'departments': departments})


@login_required(login_url='student_login')
def department_semesters(request, department_slug):
    department = get_object_or_404(Department, slug=department_slug)
    semesters = department.semesters.prefetch_related('subjects__notes').all()
    return render(
        request,
        'btech_notes/semester_list.html',
        {'department': department, 'semesters': semesters},
    )

@login_required(login_url='student_login')
def subject_list(request, sem_id):
    semester = get_object_or_404(Semester, id=sem_id)
    subjects = semester.subjects.all()
    return render(request, 'btech_notes/subject_list.html', {'semester': semester, 'subjects': subjects})

@login_required(login_url='student_login')
def subject_notes(request, sub_id):
    subject = get_object_or_404(Subject, id=sub_id)
    notes = subject.notes.all().order_by('uploaded_at')
    return render(request, 'btech_notes/subject_notes.html', {'subject': subject, 'notes': notes})