from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import datetime
import re

def validate_phone_number(value):
    """Validate phone number format"""
    # Accept various phone formats: +1-123-456-7890, (123) 456-7890, 123-456-7890, 1234567890
    phone_regex = r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
    if not re.match(phone_regex, value.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')):
        raise ValidationError('Please enter a valid phone number (e.g., +1-123-456-7890 or (123) 456-7890)')

def validate_future_date(value):
    """Validate that appointment date is in the future"""
    if value <= timezone.now().date():
        raise ValidationError('Appointment date must be in the future.')

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    name = models.CharField(
        max_length=100,
        help_text='Full name of the patient'
    )
    phone = models.CharField(
        max_length=20,
        validators=[validate_phone_number],
        help_text='Contact phone number (e.g., +1-123-456-7890)'
    )
    disease = models.CharField(
        max_length=100,
        help_text='Reason for visit / Medical condition'
    )
    date = models.DateField(
        validators=[validate_future_date],
        help_text='Preferred appointment date'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='confirmed'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'

    def __str__(self):
        return f"{self.name} - {self.date}"