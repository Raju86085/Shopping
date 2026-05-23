from django import forms

from .models import CodeSubmission


class CodeSubmissionForm(forms.ModelForm):
    class Meta:
        model = CodeSubmission
        fields = ["title", "language", "uploaded_file"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Example: views.py"}),
            "language": forms.TextInput(attrs={"placeholder": "Python, JavaScript, HTML..."}),
        }

    def clean_uploaded_file(self):
        uploaded_file = self.cleaned_data["uploaded_file"]
        allowed_extensions = (
            ".py",
            ".js",
            ".ts",
            ".html",
            ".css",
            ".json",
            ".txt",
            ".md",
        )

        if uploaded_file.size > 512 * 1024:
            raise forms.ValidationError("Upload a file smaller than 512 KB.")

        if not uploaded_file.name.lower().endswith(allowed_extensions):
            raise forms.ValidationError(
                "Supported files: .py, .js, .ts, .html, .css, .json, .txt, .md"
            )

        return uploaded_file
