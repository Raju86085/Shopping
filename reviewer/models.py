from django.db import models


class CodeSubmission(models.Model):
    title = models.CharField(max_length=200)
    language = models.CharField(max_length=80, blank=True)
    uploaded_file = models.FileField(upload_to="code_uploads/")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class CodeReview(models.Model):
    submission = models.OneToOneField(
        CodeSubmission, on_delete=models.CASCADE, related_name="review"
    )
    quality_review = models.TextField()
    optimization_suggestions = models.TextField()
    security_warnings = models.TextField()
    best_practices = models.TextField()
    bug_detection = models.TextField()
    summary_score = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for {self.submission.title}"
