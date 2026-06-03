"""
URL configuration for event_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # index page
    path('', views.index, name='index'),

    # login page
    path('login/', views.login_view, name='login'),

    # signup page
    path('signup/', views.signup_view, name='signup'),

    # logout page
    path('logout/', views.logout_view, name='logout'),

    # home page
    path('home/', views.home, name='home'),

    # edit profile page
    path('edit-profile/', views.edit_profile, name='edit_profile'),

    # Event & Venue
    path('venue/', include('venue.urls')),
    path('events/', include('events.urls')),

    # Registrations & Payments
    path('registrations/', include('registrations.urls')),
    path('payments/', include('payments.urls')),
    path('users/', include('users.urls')),
]