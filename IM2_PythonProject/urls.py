from django.contrib import admin
from django.urls import path, include
from registrations import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.index, name='index'),  # homepage
    path('registrations/', include('registrations.urls')),
    path('users/', include('users.urls')),  # ← THIS MUST BE HERE
    
]