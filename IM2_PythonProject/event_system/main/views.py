# main/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def login_view(request):
    """Display the login page and authenticate users."""
    # Redirect already-logged-in users to home
    if request.session.get('is_authenticated'):
        return redirect('home')

    error = None

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        # Authenticate using Django's built-in auth
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Log in via Django session framework
            login(request, user)
            # Also store username in session for template use
            request.session['is_authenticated'] = True
            request.session['username'] = user.username
            return redirect('home')
        else:
            error = 'Invalid username or password. Please try again.'

    return render(request, 'login.html', {'error': error})


def home_view(request):
    """Home page — requires an active session."""
    if not request.session.get('is_authenticated'):
        return redirect('login')
    return render(request, 'home.html')


def edit_profile_view(request):
    """Edit profile page — requires an active session."""
    if not request.session.get('is_authenticated'):
        return redirect('login')

    success = False

    if request.method == 'POST':
        # Update username and/or password
        new_username = request.POST.get('username', '').strip()
        new_password = request.POST.get('new_password', '').strip()

        user = request.user
        if new_username:
            user.username = new_username
            request.session['username'] = new_username  # keep session in sync

        if new_password:
            user.set_password(new_password)
            # Re-authenticate to keep the user logged in after password change
            from django.contrib.auth import update_session_auth_hash
            update_session_auth_hash(request, user)

        user.save()
        success = True

    return render(request, 'edit_profile.html', {'success': success})


def add_record_view(request):
    """Add new record page — requires an active session."""
    if not request.session.get('is_authenticated'):
        return redirect('login')

    success = False

    if request.method == 'POST':
        # Basic record creation — extend with your Registration model as needed
        record_name = request.POST.get('record_name', '').strip()
        record_date = request.POST.get('record_date', '').strip()
        record_type = request.POST.get('record_type', '').strip()
        notes       = request.POST.get('notes', '').strip()

        if record_name and record_date:
            # TODO: Save to your Registration or relevant model, e.g.:
            # Registration.objects.create(name=record_name, date=record_date, ...)
            success = True

    return render(request, 'add_record.html', {'success': success})


def logoff_view(request):
    """Clear the session and log the user out."""
    logout(request)                          # Clears Django auth session
    request.session.flush()                  # Wipes all session data
    return redirect('login')