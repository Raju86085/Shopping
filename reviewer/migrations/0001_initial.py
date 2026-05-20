# Generated manually for the reviewer app.

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="CodeSubmission",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200)),
                ("language", models.CharField(blank=True, max_length=80)),
                ("uploaded_file", models.FileField(upload_to="code_uploads/")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ["-created_at"],
            },
        ),
        migrations.CreateModel(
            name="CodeReview",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("quality_review", models.TextField()),
                ("optimization_suggestions", models.TextField()),
                ("security_warnings", models.TextField()),
                ("best_practices", models.TextField()),
                ("bug_detection", models.TextField()),
                ("summary_score", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "submission",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="review",
                        to="reviewer.codesubmission",
                    ),
                ),
            ],
        ),
    ]
