from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('data/', views.get_data),
    path('history/', views.get_history),
    path('dashboard/', views.dashboard),
    path('forecast/', views.forecast),
]
