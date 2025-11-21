from django.urls import path
from .views import upload_faers

app_name = 'ingestion'
urlpatterns = [
    path('upload/', upload_faers, name='upload_faers'),
]