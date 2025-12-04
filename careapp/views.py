from django.shortcuts import render, redirect,  get_object_or_404
from .models import Appointment
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request, 'index.html')

def starter(request):
    return render(request, 'starter-page.html')

def about(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def contact(request):
    return render(request, 'contact.html')

def apoint(request):
    if request.method == 'POST':
        MyAppointment = Appointment(
            name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            datetime=request.POST.get('date'),
            department=request.POST['department'],
            doctor=request.POST['doctor'],
            message=request.POST['message']
        )
        MyAppointment.save()
        messages.success(request, 'Your appointment has been successfully booked')
        return redirect('apoint')   # Use your URL name here

    return render(request, 'appointment.html')



def show(request):
    appointments = Appointment.objects.all()
    return render(request, 'show.html', {"appointments": appointments})

def delete(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    appointment.delete()
    return redirect('show')

def edit(request, id):
    appointment = get_object_or_404(Appointment, id=id)

    if request.method == 'POST':
        appointment.name = request.POST['name']
        appointment.email = request.POST['email']
        appointment.phone = request.POST['phone']
        appointment.datetime = request.POST['datetime']
        appointment.department = request.POST['department']
        appointment.doctor = request.POST['doctor']
        appointment.message = request.POST['message']
        appointment.save()

        messages.success(request, "Appointment updated successfully!")
        return redirect('show')  # FIXED

    return render(request, 'edit.html', {'appointment': appointment})
