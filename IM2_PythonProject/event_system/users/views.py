from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import User, Participant
from django.core.exceptions import ValidationError


@login_required(login_url='login')
def participants_list(request):
    participants = Participant.objects.all()
    return render(request, 'users/participantsList.html', {'participants': participants})


@login_required(login_url='login')
def addParticipant(request):
    users = User.objects.all()
    error = None
    success = False

    if request.method == 'POST':
        user_id = request.POST.get('user')
        student_id = request.POST.get('studentID')
        year_level = request.POST.get('yearLevel')
        course = request.POST.get('course')

        try:
            user = User.objects.get(pk=user_id)

            # Check if participant already exists for this user
            if Participant.objects.filter(user=user).exists():
                error = "A participant already exists for this user."
            else:
                participant = Participant(
                    user=user,
                    studentID=student_id,
                    yearLevel=int(year_level),
                    course=course,
                )
                participant.full_clean()  # runs clean() validation
                participant.save()
                success = True

        except User.DoesNotExist:
            error = "Selected user does not exist."
        except ValueError:
            error = "Year level must be a valid number."
        except ValidationError as e:
            error = " ".join(e.messages)

    return render(request, 'users/addParticipant.html', {
        'users': users,
        'error': error,
        'success': success,
    })


@login_required(login_url='login')
def deleteParticipant(request, pk):
    participant = get_object_or_404(Participant, pk=pk)
    participant.delete()
    return redirect('participants_list')