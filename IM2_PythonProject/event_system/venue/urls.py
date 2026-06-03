from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='venue'),
    path('addNewVenue/', views.add_venue, name='add_venue'),
    path('edit/<int:id>/', views.edit_venue, name='edit_venue'),
    path('delete/<int:id>/', views.delete_venue, name='delete_venue'),
]