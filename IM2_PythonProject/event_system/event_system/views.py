from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from events.models import Event   # 👈 IMPORT YOUR MODEL


# =======================
# INDEX
# =======================
def index(request):
    return render(request, 'index.html')


# =======================
# LOGIN
# =======================
def login_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# =======================
# SIGNUP
# =======================
def signup_view(request):

    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        messages.success(request, "Account created! Please login.")
        return redirect('login')

    return render(request, 'signup.html')


# =======================
# LOGOUT
# =======================
def logout_view(request):
    logout(request)
    return redirect('login')


# =======================
# HOME (PROTECTED)
# =======================
@login_required(login_url='login')
def home(request):
    return render(request, 'home.html')


# =======================
# EVENTS LIST
# =======================
@login_required(login_url='login')
def events(request):
    data = Event.objects.all()
    return render(request, 'events/index.html', {'events': data})


# =======================
# ADD EVENT
# =======================
@login_required(login_url='login')
def add_event(request):

    if request.method == 'POST':
        Event.objects.create(
            eventName=request.POST.get('eventName'),
            eventDate=request.POST.get('eventDate'),
            startTime=request.POST.get('startTime'),
            endTime=request.POST.get('endTime'),
            capacity=request.POST.get('capacity'),
            description=request.POST.get('description'),
        )
        return redirect('events')

    return render(request, 'events/addNewEvent.html')


# =======================
# EDIT EVENT
# =======================
@login_required(login_url='login')
def edit_event(request, id):

    event = get_object_or_404(Event, id=id)

    if request.method == 'POST':
        event.eventName = request.POST.get('eventName')
        event.eventDate = request.POST.get('eventDate')
        event.startTime = request.POST.get('startTime')
        event.endTime = request.POST.get('endTime')
        event.capacity = request.POST.get('capacity')
        event.description = request.POST.get('description')
        event.save()

        return redirect('events')

    return render(request, 'events/editEvent.html', {'event': event})


# =======================
# DELETE EVENT
# =======================
@login_required(login_url='login')
def delete_event(request, id):

    event = get_object_or_404(Event, id=id)
    event.delete()

    return redirect('events')

# =======================
# EDIT PROFILE
# =======================
@login_required(login_url='login')
def edit_profile(request):

    user = request.user

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')

        # check if username already exists (except current user)
        if User.objects.exclude(id=user.id).filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('edit_profile')

        # update fields
        user.username = username
        user.email = email
        user.first_name = first_name
        user.last_name = last_name

        # update password (if entered)
        if password:
            user.set_password(password)

        user.save()

        messages.success(request, "Profile updated successfully!")

        # IMPORTANT: re-login after password change
        if password:
            user = authenticate(username=username, password=password)
            login(request, user)

        return redirect('home')

    return render(request, 'editProfile.html')