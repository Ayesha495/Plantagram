from django.urls import path

from . import views

urlpatterns = [
    path("healthz/", views.healthz, name="healthz"),
    path("internal/jobs/<slug:name>/", views.run_job, name="run-job"),
]
