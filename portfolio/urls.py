from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_project, name='add_project'),
    path('delete/<int:pk>/', views.delete_project, name='delete_project'),
]
