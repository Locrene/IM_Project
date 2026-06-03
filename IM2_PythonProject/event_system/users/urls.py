from django.urls import path
from . import views

urlpatterns = [
    path('participants/', views.participants_list, name='participants_list'),
    path('participants/add/', views.addParticipant, name='addParticipant'),
    path('participants/delete/<int:pk>/', views.deleteParticipant, name='deleteParticipant'),
]