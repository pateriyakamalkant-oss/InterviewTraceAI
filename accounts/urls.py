from django.urls import path
from . import views

urlpatterns = [
    path("start-session/", views.start_session),
    path("dashboard-data/", views.dashboard_data),
    path("summary-data/", views.summary_data),
    path("dashboard/", views.dashboard),
    path("download-report/", views.download_report),
]