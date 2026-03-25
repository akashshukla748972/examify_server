from django.urls import path
from .views import ExamView

urlpatterns = [
    path('', ExamView.as_view())
]