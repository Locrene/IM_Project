from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='registrations_list'),
    path('add/', views.addNewRegistration, name='addNewRegistration'),
    path('delete/<int:pk>/', views.deleteRegistration, name='deleteRegistration'),
]