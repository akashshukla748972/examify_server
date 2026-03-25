from django.urls import path, include

urlpatterns = [
    path('exams/', include('apps.exams.urls'))
]