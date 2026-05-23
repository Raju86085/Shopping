from django.urls import path

from . import views

app_name = "reviewer"

urlpatterns = [
    path("", views.review_list, name="list"),
    path("upload/", views.upload_code, name="upload"),
    path("reviews/<int:pk>/", views.review_detail, name="detail"),
]
