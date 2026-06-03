from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Registration
from users.models import Participant
from events.models import Event
from django.core.exceptions import ValidationError


@login_required(login_url='login')
def index(request):
    registrations = Registration.objects.all()
    return render(request, 'registrations/index.html', {'registrations': registrations})


@login_required(login_url='login')
def addNewRegistration(request):
    participants = Participant.objects.all()
    events = Event.objects.all()
    error = None
    success = False

    if request.method == 'POST':
        registration_date = request.POST.get('registrationDate')
        status = request.POST.get('status', 'Pending')
        participant_id = request.POST.get('participant')
        event_id = request.POST.get('event')

        try:
            participant = Participant.objects.get(pk=participant_id)
            event = Event.objects.get(pk=event_id)

            registration = Registration(
                registrationDate=registration_date,
                status=status,
                participant=participant,
                event=event,
            )
            registration.full_clean()  # runs the clean() validation
            registration.save()
            success = True

        except Participant.DoesNotExist:
            error = "Selected participant does not exist."
        except Event.DoesNotExist:
            error = "Selected event does not exist."
        except ValidationError as e:
            error = " ".join(e.messages)

    return render(request, 'registrations/addNewRegistration.html', {
        'participants': participants,
        'events': events,
        'error': error,
        'success': success,
    })


@login_required(login_url='login')
def deleteRegistration(request, pk):
    registration = get_object_or_404(Registration, pk=pk)
    registration.delete()
    return redirect('registrations_list')