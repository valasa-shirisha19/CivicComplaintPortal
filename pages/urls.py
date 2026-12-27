
from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('complaints/register/', views.register_complaint, name='register_complaint'),
    path('complaints/track/', views.track_complaint, name='track_complaint'),
]
