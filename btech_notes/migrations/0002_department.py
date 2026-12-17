import django.db.models.deletion
from django.db import migrations, models


def assign_existing_semesters(apps, schema_editor):
    Department = apps.get_model("btech_notes", "Department")
    Semester = apps.get_model("btech_notes", "Semester")
    unassigned_semesters = Semester.objects.filter(department__isnull=True)
    if not unassigned_semesters.exists():
        return

    department, _ = Department.objects.get_or_create(
        slug="existing-data",
        defaults={
            "name": "Existing data",
            "curriculum_source_url": "",
        },
    )
    unassigned_semesters.update(department=department)


class Migration(migrations.Migration):

    dependencies = [
        ("btech_notes", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="Department",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("name", models.CharField(max_length=120, unique=True)),
                ("slug", models.SlugField(max_length=120, unique=True)),
                ("curriculum_source_url", models.URLField(blank=True)),
            ],
            options={
                "ordering": ["name"],
            },
        ),
        migrations.AlterField(
            model_name="semester",
            name="number",
            field=models.PositiveSmallIntegerField(),
        ),
        migrations.AddField(
            model_name="semester",
            name="department",
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="semesters",
                to="btech_notes.department",
            ),
        ),
        migrations.RunPython(assign_existing_semesters, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="semester",
            name="department",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="semesters",
                to="btech_notes.department",
            ),
        ),
        migrations.AddConstraint(
            model_name="semester",
            constraint=models.UniqueConstraint(
                fields=("department", "number"),
                name="unique_semester_per_department",
            ),
        ),
        migrations.AlterModelOptions(
            name="semester",
            options={"ordering": ["number"]},
        ),
    ]
