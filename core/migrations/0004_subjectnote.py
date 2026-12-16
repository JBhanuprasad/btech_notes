from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0003_employee"),
    ]

    operations = [
        migrations.CreateModel(
            name="SubjectNote",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("subject", models.CharField(choices=[("Mathematics", "Mathematics"), ("Physics", "Physics"), ("Chemistry", "Chemistry"), ("Computer Science", "Computer Science"), ("English", "English")], max_length=50)),
                ("title", models.CharField(max_length=200)),
                ("pdf", models.FileField(upload_to="subject-notes/")),
                ("uploaded_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-uploaded_at"]},
        ),
    ]
