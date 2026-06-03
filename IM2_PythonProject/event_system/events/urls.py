from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='events'),
    path('addNewEvent/', views.add_new_event, name='add_event'),
    path('edit/<int:id>/', views.edit_event, name='edit_event'),
    path('delete/<int:id>/', views.delete_event, name='delete_event'),
]