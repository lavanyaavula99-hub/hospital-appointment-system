from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.core.exceptions import ValidationError
from .models import Appointment
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import AppointmentSerializer
from django.utils import timezone
from django.contrib import messages



def home(request):
    return render(request, 'appointments/home.html')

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
    cancelled = Appointment.objects.filter(status='cancelled').count()
    patients = total - cancelled
    confirmed = Appointment.objects.filter(status='confirmed').count()
    recent = Appointment.objects.all().order_by('-created_at')[:5]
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
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        disease = request.POST.get('disease', '').strip()
        date = request.POST.get('date')
        
        # Validation checks
        errors = []
        
        if not name:
            errors.append('Please enter your full name.')
        if not phone:
            errors.append('Please enter your phone number.')
        if not disease:
            errors.append('Please enter the reason for your visit.')
        if not date:
            errors.append('Please select an appointment date.')
        
        if errors:
            return render(request, 'appointments/patient.html', {'errors': errors})
        
        try:
            # Create appointment with validation
            appointment = Appointment(
                name=name,
                phone=phone,
                disease=disease,
                date=date
            )
            appointment.full_clean()  # Runs model validation
            appointment.save()
            
            return render(request, 'appointments/confirmation.html', {
                'name': name,
                'phone': phone,
                'disease': disease,
                'date': date
            })
        except ValidationError as e:
            errors = [str(error) for error in e.messages]
            return render(request, 'appointments/patient.html', {
                'errors': errors,
                'form_data': {
                    'name': name,
                    'phone': phone,
                    'disease': disease,
                    'date': date
                }
            })
    
    return render(request, 'appointments/patient.html')

def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointments/appointment_list.html', {
        'appointments': appointments
    })

def update_appointment(request, id):
    try:
        appointment = Appointment.objects.get(id=id)
    except Appointment.DoesNotExist:
        return redirect('appointment_list')
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        disease = request.POST.get('disease', '').strip()
        date = request.POST.get('date')
        
        # Validation checks
        errors = []
        
        if not name:
            errors.append('Please enter your full name.')
        if not phone:
            errors.append('Please enter your phone number.')
        if not disease:
            errors.append('Please enter the reason for your visit.')
        if not date:
            errors.append('Please select an appointment date.')
        
        if errors:
            return render(request, 'appointments/update.html', {
                'appointment': appointment,
                'errors': errors
            })
        
        try:
            appointment.name = name
            appointment.phone = phone
            appointment.disease = disease
            appointment.date = date
            appointment.full_clean()  # Runs model validation
            appointment.save()
            return redirect('appointment_list')
        except ValidationError as e:
            errors = [str(error) for error in e.messages]
            return render(request, 'appointments/update.html', {
                'appointment': appointment,
                'errors': errors
            })
    
    return render(request, 'appointments/update.html', {
        'appointment': appointment
    })


def delete_appointment(request, id):
    try:
        appointment = Appointment.objects.get(id=id)
        appointment.status = 'cancelled'
        appointment.save()
    except Appointment.DoesNotExist:
        pass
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
        try:
            serializer.save()
            return Response({
                'message': 'Appointment booked successfully!',
                'data': serializer.data
            }, status=201)
        except ValidationError as e:
            return Response({
                'message': 'Validation error',
                'errors': e.messages
            }, status=400)
    return Response({
        'message': 'Invalid data',
        'errors': serializer.errors
    }, status=400)

@api_view(['DELETE'])
def api_delete(request, id):
    try:
        appointment = Appointment.objects.get(id=id)
        appointment.delete()
        return Response({'message': 'Appointment deleted successfully!'})
    except Appointment.DoesNotExist:
        return Response({
            'message': 'Appointment not found!'
        }, status=404)


def doctor_logout(request):
    logout(request)
    return redirect('home')