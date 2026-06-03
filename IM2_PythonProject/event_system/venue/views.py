from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Venue
from .forms import VenueForm


@login_required(login_url='login')
def index(request):
    venues = Venue.objects.all()
    return render(request, 'venue/index.html', {'venues': venues})


@login_required(login_url='login')
def add_venue(request):
    form = VenueForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('venue')

    return render(request, 'venue/addNewVenue.html', {'form': form})


@login_required(login_url='login')
def edit_venue(request, id):
    venue = get_object_or_404(Venue, venueID=id)  # ✅ IMPORTANT
    form = VenueForm(request.POST or None, instance=venue)

    if form.is_valid():
        form.save()
        return redirect('venue')

    return render(request, 'venue/addNewVenue.html', {'form': form})


def delete_venue(request, id):
    venue = get_object_or_404(Venue, venueID=id)  # ✅ IMPORTANT
    venue.delete()
    return redirect('venue')