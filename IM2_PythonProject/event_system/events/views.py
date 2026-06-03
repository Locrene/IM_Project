from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import EventForm
from .models import Event


@login_required(login_url='login')
def index(request):
    events = Event.objects.all()
    return render(request, 'events/index.html', {'events': events})


@login_required(login_url='login')
def add_new_event(request):
    form = EventForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('events')
        else:
            print(form.errors)   # 👈 This will show the error in terminal

    return render(request, 'events/addNewEvent.html', {'form': form})


# ✏️ EDIT
@login_required(login_url='login')
def edit_event(request, id):
    event = get_object_or_404(Event, id=id)
    form = EventForm(request.POST or None, instance=event)

    if form.is_valid():
        form.save()
        return redirect('events')

    return render(request, 'events/addNewEvent.html', {'form': form})


# 🗑 DELETE
@login_required(login_url='login')
def delete_event(request, id):
    event = get_object_or_404(Event, id=id)
    event.delete()
    return redirect('events')