from django.contrib import admin

from .models import CodeReview, CodeSubmission


@admin.register(CodeSubmission)
class CodeSubmissionAdmin(admin.ModelAdmin):
    list_display = ["title", "language", "created_at"]
    search_fields = ["title", "language"]
    list_filter = ["language", "created_at"]


@admin.register(CodeReview)
class CodeReviewAdmin(admin.ModelAdmin):
    list_display = ["submission", "summary_score", "created_at"]
    search_fields = ["submission__title"]
