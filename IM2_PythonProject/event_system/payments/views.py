from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Payment
from registrations.models import Registration


@login_required(login_url='login')
def index(request):
    payments = Payment.objects.all()
    return render(request, 'payments/index.html', {'payments': payments})


@login_required(login_url='login')
def addPayment(request):
    registrations = Registration.objects.all()
    error = None
    success = False

    if request.method == 'POST':
        registration_id = request.POST.get('registration')
        receipt_number = request.POST.get('receipt_number')
        amount = request.POST.get('amount')
        payment_status = request.POST.get('payment_status', 'PENDING')

        try:
            registration = Registration.objects.get(pk=registration_id)

            payment = Payment(
                registration=registration,
                receipt_number=receipt_number,
                amount=amount,
                payment_status=payment_status,
            )
            payment.save()
            success = True

        except Registration.DoesNotExist:
            error = "Selected registration does not exist."
        except Exception as e:
            error = str(e)

    return render(request, 'payments/addPayment.html', {
        'registrations': registrations,
        'error': error,
        'success': success,
    })


@login_required(login_url='login')
def deletePayment(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    payment.delete()
    return redirect('payments_list')