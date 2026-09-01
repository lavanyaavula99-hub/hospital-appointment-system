# Generated migration for adding phone number and validations

from django.db import migrations, models
import appointments.models


class Migration(migrations.Migration):

    dependencies = [
        ('appointments', '0002_remove_appointment_doctor_appointment_status'),
    ]

    operations = [
        migrations.AddField(
            model_name='appointment',
            name='phone',
            field=models.CharField(
                default='',
                help_text='Contact phone number (e.g., +1-123-456-7890)',
                max_length=20,
                validators=[appointments.models.validate_phone_number],
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='appointment',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, null=True),
        ),
        migrations.AlterField(
            model_name='appointment',
            name='date',
            field=models.DateField(
                help_text='Preferred appointment date',
                validators=[appointments.models.validate_future_date],
            ),
        ),
        migrations.AlterField(
            model_name='appointment',
            name='disease',
            field=models.CharField(
                help_text='Reason for visit / Medical condition',
                max_length=100,
            ),
        ),
        migrations.AlterField(
            model_name='appointment',
            name='name',
            field=models.CharField(
                help_text='Full name of the patient',
                max_length=100,
            ),
        ),
        migrations.AlterField(
            model_name='appointment',
            name='status',
            field=models.CharField(
                choices=[('confirmed', 'Confirmed'), ('cancelled', 'Cancelled')],
                default='confirmed',
                max_length=20,
            ),
        ),
        migrations.AlterModelOptions(
            name='appointment',
            options={
                'ordering': ['-created_at'],
                'verbose_name': 'Appointment',
                'verbose_name_plural': 'Appointments',
            },
        ),
    ]
