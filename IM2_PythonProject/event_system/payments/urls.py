from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='payments_list'),
    path('add/', views.addPayment, name='add_payment'),
    path('delete/<int:pk>/', views.deletePayment, name='deletePayment'),
]