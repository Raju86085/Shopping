from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .ai_review import analyze_code
from .forms import CodeSubmissionForm
from .models import CodeReview, CodeSubmission


def review_list(request):
    submissions = CodeSubmission.objects.select_related("review")
    return render(request, "reviewer/review_list.html", {"submissions": submissions})


def upload_code(request):
    if request.method == "POST":
        form = CodeSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save()
            result = analyze_code(submission.uploaded_file.path)
            CodeReview.objects.create(submission=submission, **result)
            messages.success(request, "Code review completed.")
            return redirect("reviewer:detail", pk=submission.pk)
    else:
        form = CodeSubmissionForm()

    return render(request, "reviewer/upload.html", {"form": form})


def review_detail(request, pk):
    submission = get_object_or_404(
        CodeSubmission.objects.select_related("review"), pk=pk
    )
    return render(request, "reviewer/review_detail.html", {"submission": submission})
