import django.db.models.deletion
from django.db import migrations, models
from django.db.models import Q


YEAR_NAMES = {
    1: "1st Year",
    2: "2nd Year",
    3: "3rd Year",
    4: "4th Year",
}


def backfill_legacy_semesters(apps, schema_editor):
    database = schema_editor.connection.alias
    Semester = apps.get_model("notes", "Semester")
    Course = apps.get_model("notes", "Course")
    AcademicYear = apps.get_model("notes", "AcademicYear")

    legacy_semesters = list(
        Semester.objects.using(database)
        .order_by("semester_number")
        .values("id", "semester_number")
    )
    invalid_numbers = [
        row["semester_number"]
        for row in legacy_semesters
        if row["semester_number"] < 1 or row["semester_number"] > 8
    ]
    if invalid_numbers:
        raise RuntimeError(
            "Cannot migrate notes semesters outside 1-8. "
            "Correct these semester_number values first: "
            + ", ".join(str(number) for number in invalid_numbers)
        )

    if not legacy_semesters:
        return

    course, _ = Course.objects.using(database).get_or_create(
        course_name="B.Tech",
        branch_name="Unassigned",
    )
    academic_years = {}
    for year_number, year_name in YEAR_NAMES.items():
        academic_years[year_number], _ = AcademicYear.objects.using(
            database
        ).get_or_create(
            course_id=course.pk,
            year_number=year_number,
            defaults={"year_name": year_name},
        )

    existing_numbers = set()
    for row in legacy_semesters:
        semester_number = row["semester_number"]
        year_number = (semester_number + 1) // 2
        term_number = 1 if semester_number % 2 else 2
        semester_code = f"{year_number}-{term_number}"
        Semester.objects.using(database).filter(pk=row["id"]).update(
            semester_code=semester_code,
            academic_year_id=academic_years[year_number].pk,
        )
        existing_numbers.add(semester_number)

    for semester_number in range(1, 9):
        if semester_number in existing_numbers:
            continue

        year_number = (semester_number + 1) // 2
        term_number = 1 if semester_number % 2 else 2
        Semester.objects.using(database).create(
            semester_number=semester_number,
            semester_name=f"{YEAR_NAMES[year_number]} - Semester {term_number}",
            semester_code=f"{year_number}-{term_number}",
            academic_year_id=academic_years[year_number].pk,
        )


class Migration(migrations.Migration):

    dependencies = [
        ("notes", "0003_academicyear_course_alter_semester_options_and_more"),
    ]

    operations = [
        migrations.RunPython(backfill_legacy_semesters, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="semester",
            name="semester_code",
            field=models.CharField(
                choices=[
                    ("1-1", "1-1"),
                    ("1-2", "1-2"),
                    ("2-1", "2-1"),
                    ("2-2", "2-2"),
                    ("3-1", "3-1"),
                    ("3-2", "3-2"),
                    ("4-1", "4-1"),
                    ("4-2", "4-2"),
                ],
                max_length=3,
            ),
        ),
        migrations.AlterField(
            model_name="semester",
            name="academic_year",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="semesters",
                to="notes.academicyear",
            ),
        ),
        migrations.AddConstraint(
            model_name="semester",
            constraint=models.CheckConstraint(
                condition=(
                    Q(semester_code="1-1", semester_number=1)
                    | Q(semester_code="1-2", semester_number=2)
                    | Q(semester_code="2-1", semester_number=3)
                    | Q(semester_code="2-2", semester_number=4)
                    | Q(semester_code="3-1", semester_number=5)
                    | Q(semester_code="3-2", semester_number=6)
                    | Q(semester_code="4-1", semester_number=7)
                    | Q(semester_code="4-2", semester_number=8)
                ),
                name="notes_semester_code_matches_number",
            ),
        ),
        migrations.AddConstraint(
            model_name="academicyear",
            constraint=models.CheckConstraint(
                condition=Q(year_number__gte=1, year_number__lte=4),
                name="notes_academic_year_number_range",
            ),
        ),
    ]
