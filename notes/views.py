from pathlib import Path

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_http_methods

from .forms import StudyMaterialForm
from .models import Semester, StudyMaterial, Subject, Topic, Unit


def notes_dashboard(request):
    semesters = Semester.objects.all()
    return render(request, "notes/dashboard.html", {"semesters": semesters})


def semester_subjects(request, semester_id):
    semester = get_object_or_404(Semester, pk=semester_id)
    subjects = semester.subjects.all()
    return render(
        request,
        "notes/semester_subjects.html",
        {"semester": semester, "subjects": subjects},
    )


def subject_units(request, subject_id):
    subject = get_object_or_404(
        Subject.objects.select_related("semester"),
        pk=subject_id,
    )
    units = subject.units.all()
    return render(
        request,
        "notes/subject_units.html",
        {"subject": subject, "units": units},
    )


def unit_topics(request, unit_id):
    unit = get_object_or_404(
        Unit.objects.select_related("subject", "subject__semester"),
        pk=unit_id,
    )
    topics = unit.topics.all()
    return render(
        request,
        "notes/unit_topics.html",
        {"unit": unit, "topics": topics},
    )


def student_notes(request, subject_id):
    subject = get_object_or_404(
        Subject.objects.select_related("semester"),
        pk=subject_id,
    )
    notes = (
        StudyMaterial.objects.filter(subject=subject)
        .select_related("semester", "subject", "unit", "topic")
    )
    return render(
        request,
        "notes/student_notes.html",
        {"subject": subject, "notes": notes},
    )


@login_required
@require_http_methods(["GET", "POST"])
def upload_notes(request):
    if request.method == "POST":
        form = StudyMaterialForm(request.POST, request.FILES)
        if form.is_valid():
            note = form.save()
            messages.success(request, "PDF notes uploaded successfully.")
            return redirect("notes_student_notes", subject_id=note.subject_id)

        messages.error(request, "Please correct the errors below and try again.")
    else:
        form = StudyMaterialForm()

    return render(request, "notes/upload_notes.html", {"form": form})


@require_GET
def download_notes(request, note_id):
    note = get_object_or_404(StudyMaterial, pk=note_id)
    try:
        pdf_file = note.pdf_file.open("rb")
    except FileNotFoundError:
        messages.error(request, "The PDF file is no longer available.")
        return redirect("notes_student_notes", subject_id=note.subject_id)

    return FileResponse(
        pdf_file,
        as_attachment=True,
        filename=Path(note.pdf_file.name).name,
        content_type="application/pdf",
    )


@require_GET
def search_notes(request):
    notes = StudyMaterial.objects.select_related(
        "semester",
        "subject",
        "unit",
        "topic",
    )
    selected_filters = {}
    filter_errors = False

    for field in ("semester", "subject", "unit", "topic"):
        value = request.GET.get(field, "").strip()
        if not value:
            continue

        try:
            record_id = int(value)
            if record_id < 1:
                raise ValueError
        except ValueError:
            messages.error(request, f"Choose a valid {field}.")
            filter_errors = True
            continue

        selected_filters[field] = value
        notes = notes.filter(**{f"{field}_id": record_id})

    if filter_errors:
        notes = notes.none()

    return render(
        request,
        "notes/search_results.html",
        {
            "notes": notes,
            "semesters": Semester.objects.all(),
            "subjects": Subject.objects.select_related("semester"),
            "units": Unit.objects.select_related("subject"),
            "topics": Topic.objects.select_related("unit"),
            "selected_filters": selected_filters,
        },
    )
