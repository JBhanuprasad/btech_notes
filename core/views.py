from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CollegeForm, StudentForm, StudyMaterialForm, SubjectNoteForm
from .models import College, Semester, Student, Subject, SubjectNote, Unit


@login_required
def home(request):
    return render(request, "core/home.html")


def employee_form(request):
    return render(request, "core/employee_form.html")


@login_required
def college_form(request):
    if request.method == "POST":
        form = CollegeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "College details were saved.")
            return redirect("college_form")
    else:
        form = CollegeForm()

    colleges = College.objects.order_by("-created_at")
    return render(
        request,
        "core/college_form.html",
        {"form": form, "colleges": colleges},
    )


def student_notes(request):
    if request.method == "POST":
        form = SubjectNoteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "PDF note was uploaded.")
            return redirect("student_notes")
    else:
        form = SubjectNoteForm()

    return render(
        request,
        "core/student_notes.html",
        {
            "note_form": form,
            "subject_notes": SubjectNote.objects.select_related("subject"),
        },
    )


def semester_notes(request):
    query = request.GET.get("q", "").strip()
    notes = SubjectNote.objects.filter(subject__isnull=False).select_related(
        "semester", "subject", "unit"
    )
    if query:
        notes = notes.filter(
            Q(subject__subject_name__icontains=query)
            | Q(subject__subject_code__icontains=query)
            | Q(title__icontains=query)
        )
    else:
        notes = notes.none()

    return render(
        request,
        "core/semester_notes.html",
        {
            "semesters": Semester.objects.order_by("semester_number"),
            "query": query,
            "notes": notes,
        },
    )


def semester_subjects(request, semester_id):
    semester = get_object_or_404(Semester, pk=semester_id)
    subjects = semester.subjects.annotate(unit_count=Count("units")).order_by(
        "subject_name"
    )
    return render(
        request,
        "core/semester_subjects.html",
        {"semester": semester, "subjects": subjects},
    )


def subject_units(request, subject_id):
    subject = get_object_or_404(Subject.objects.select_related("semester"), pk=subject_id)
    units = subject.units.annotate(topic_count=Count("topics")).order_by(
        "unit_number"
    )
    return render(
        request,
        "core/subject_units.html",
        {"subject": subject, "units": units},
    )


def unit_topics(request, unit_id):
    unit = get_object_or_404(
        Unit.objects.select_related("subject", "subject__semester"),
        pk=unit_id,
    )
    topics = unit.topics.prefetch_related("study_materials").all()
    general_notes = unit.study_materials.filter(topic__isnull=True)
    return render(
        request,
        "core/unit_topics.html",
        {"unit": unit, "topics": topics, "general_notes": general_notes},
    )


@login_required
def study_material_upload(request):
    initial = {}
    unit_id = request.GET.get("unit")
    if unit_id:
        unit = get_object_or_404(
            Unit.objects.select_related("subject", "subject__semester"),
            pk=unit_id,
        )
        initial = {
            "semester": unit.subject.semester,
            "subject": unit.subject,
            "unit": unit,
        }

    if request.method == "POST":
        form = StudyMaterialForm(request.POST, request.FILES)
        if form.is_valid():
            note = form.save(commit=False)
            note.uploaded_by = request.user
            note.save()
            messages.success(request, "Your PDF notes were uploaded.")
            return redirect("unit_topics", unit_id=note.unit_id)
    else:
        form = StudyMaterialForm(initial=initial)

    return render(request, "core/study_material_upload.html", {"form": form})


def view_study_material(request, note_id):
    note = get_object_or_404(SubjectNote, pk=note_id, subject__isnull=False)
    return FileResponse(
        note.pdf.open("rb"),
        as_attachment=False,
        filename=note.pdf.name.rsplit("/", 1)[-1],
        content_type="application/pdf",
    )


def download_study_material(request, note_id):
    note = get_object_or_404(SubjectNote, pk=note_id, subject__isnull=False)
    return FileResponse(
        note.pdf.open("rb"),
        as_attachment=True,
        filename=note.pdf.name.rsplit("/", 1)[-1],
        content_type="application/pdf",
    )


def student_details(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student details were saved.")
            return redirect("student_details")
    else:
        form = StudentForm()

    students = Student.objects.order_by("-graduation_year", "full_name")
    return render(
        request,
        "core/student_form.html",
        {"form": form, "students": students},
    )