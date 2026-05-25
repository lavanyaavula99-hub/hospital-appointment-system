from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import Appointment
from rest_framework.decorators import api_view
from rest_framework.response import Response
from.serializers import AppointmentSerializer
from django.utils import timezone



def home(request):
    return render(request, 'appointments/home.html')

def login_page(request):
    return render(request, 'appointments/login.html')

def doctor_login(request):
    error = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            error = 'Invalid username or password!'
    return render(request, 'appointments/doctor_login.html', {'error': error})



def doctor_dashboard(request):
    total = Appointment.objects.count()
    cancelled = Appointment.objects.filter(status='Cancelled').count()
    patients = total - cancelled
    confirmed = Appointment.objects.filter(status='Confirmed').count()
    recent = Appointment.objects.all().order_by('-id')[:5]
    today = timezone.now().date()
    today_appointments = Appointment.objects.filter(date=today)
    
    return render(request, 'appointments/dashboard.html', {
        'total': total,
        'cancelled': cancelled,
        'patients': patients,
        'confirmed': confirmed,
        'recent': recent,
        'today': today,
        'today_appointments': today_appointments,
        'doctor_name': request.user.username,
    })



def patient_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        disease = request.POST.get('disease')
        date = request.POST.get('date')
        Appointment.objects.create(name=name, disease=disease, date=date)
        return render(request, 'appointments/confirmation.html', {
            'name': name, 'disease': disease, 'date': date
        })
    return render(request, 'appointments/patient.html')

def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointments/appointment_list.html', {
        'appointments': appointments
    })

def update_appointment(request, id):
    appointment = Appointment.objects.get(id=id)
    if request.method == 'POST':
        appointment.name = request.POST.get('name')
        appointment.disease = request.POST.get('disease')
        appointment.date = request.POST.get('date')
        appointment.save()
        return redirect('appointment_list')
    return render(request, 'appointments/update.html', {
        'appointment': appointment
    })


def delete_appointment(request, id):
    appointment = Appointment.objects.get(id=id)
    appointment.status = 'Cancelled'
    appointment.save()
    return redirect('appointment_list')


@api_view(['GET'])
def api_appointments(request):
    appointments = Appointment.objects.all()
    serializer = AppointmentSerializer(appointments, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def api_book(request):
    serializer = AppointmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Appointment booked!', 'data': serializer.data})
    return Response(serializer.errors)

@api_view(['DELETE'])
def api_delete(request, id):
    appointment = Appointment.objects.get(id=id)
    appointment.delete()
    return Response({'message': 'Appointment deleted!'})