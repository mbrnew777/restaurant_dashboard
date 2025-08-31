from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('export/', views.export_reviews, name='export_reviews'),
]
