# Hospital Appointment Management System

A Django-based web application for managing hospital appointments with doctor dashboards and patient booking functionality.

## Features

- **Patient Appointment Booking**: Patients can book appointments with their name, phone number, disease/reason, and preferred date
- **Doctor Dashboard**: Doctors can view appointment statistics and today's appointments  
- **Appointment Management**: View, update, and cancel appointments
- **REST API**: Complete API endpoints for programmatic access
- **Status Tracking**: Appointments can be confirmed or cancelled
- **Input Validation**: Phone number format validation and future date validation
- **Error Handling**: User-friendly error messages for invalid submissions

## Project Structure

```
hospital_appointment/
├── appointments/          # Main application
│   ├── models.py         # Appointment model with validation
│   ├── views.py          # Views and API endpoints
│   ├── urls.py           # URL routing
│   ├── serializers.py    # DRF serializers
│   ├── admin.py          # Admin panel configuration
│   ├── templates/        # HTML templates
│   │   └── appointments/
│   │       ├── home.html                 # Home page
│   │       ├── doctor_login.html         # Doctor login form
│   │       ├── patient.html              # Patient booking form
│   │       ├── dashboard.html            # Doctor dashboard
│   │       ├── appointment_list.html     # View all appointments
│   │       ├── update.html               # Update appointment form
│   │       └── confirmation.html         # Booking confirmation
│   ├── static/           # Static files
│   │   └── appointments/
│   │       ├── forms.css         # Responsive form styles
│   │       ├── home.css          # Home page styles
│   │       ├── style.css         # Other styles
│   │       └── static.css        # Base styles
│   └── migrations/       # Database migrations
├── hospital_appointment/ # Project configuration
│   ├── settings.py       # Django settings
│   ├── urls.py           # Project URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── db.sqlite3            # SQLite database
├── manage.py             # Django management script
└── env/                  # Python virtual environment
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Activate Virtual Environment

**On Windows (PowerShell):**
```powershell
.\env\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
.\env\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
source env/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install the core packages:
```bash
pip install django==6.0.5 djangorestframework==3.17.1
```

### Step 3: Run Migrations

First, create the migration for the new phone field:
```bash
python manage.py makemigrations
```

Then apply all migrations:
```bash
python manage.py migrate
```

If you get conflicts, you can apply the migration directly:
```bash
python manage.py migrate appointments 0003_add_phone_and_validations
```

### Step 4: Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. Use this to log in as a doctor.

## Running the Project

### Start Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000**

### Access Points

| URL | Purpose |
|-----|---------|
| `http://127.0.0.1:8000/` | Home page |
| `http://127.0.0.1:8000/doctor/login/` | Doctor login |
| `http://127.0.0.1:8000/patient/` | Patient appointment booking |
| `http://127.0.0.1:8000/appointments/` | View all appointments |
| `http://127.0.0.1:8000/dashboard/` | Doctor dashboard (requires login) |
| `http://127.0.0.1:8000/admin/` | Django admin panel |

## API Endpoints

All API endpoints return JSON responses.

### Get All Appointments
```
GET /api/appointments/
```

### Book Appointment
```
POST /api/book/
Content-Type: application/json

{
    "name": "John Doe",
    "phone": "+1-123-456-7890",
    "disease": "Flu",
    "date": "2024-12-25"
}
```

Response (Success):
```json
{
    "message": "Appointment booked successfully!",
    "data": {
        "id": 1,
        "name": "John Doe",
        "phone": "+1-123-456-7890",
        "disease": "Flu",
        "date": "2024-12-25",
        "status": "confirmed",
        "created_at": "2024-12-20T10:30:00Z"
    }
}
```

### Delete Appointment
```
DELETE /api/delete/<id>/
```

## Models

### Appointment Model

| Field | Type | Description | Validation |
|-------|------|-------------|-----------|
| `name` | CharField | Patient name | Required, max 100 chars |
| `phone` | CharField | Contact phone number | Required, valid phone format |
| `disease` | CharField | Reason for visit | Required, max 100 chars |
| `date` | DateField | Appointment date | Required, must be future date |
| `status` | CharField | 'confirmed' or 'cancelled' | Default: 'confirmed' |
| `created_at` | DateTimeField | Timestamp of booking | Auto-generated |

**Phone Number Format Accepted:**
- +1-123-456-7890
- (123) 456-7890
- 123-456-7890
- 1234567890

**Date Validation:**
- Must be a future date (cannot book past appointments)

## Usage Workflow

1. **Patient Books Appointment**
   - Visit `/patient/` form
   - Enter name, disease, and preferred date
   - Confirmation page displayed

2. **Doctor Views Appointments**
   - Login at `/doctor/login/` with superuser credentials
   - Access `/dashboard/` to see statistics
   - View `/appointments/` for all appointments

3. **Manage Appointments**
   - Update appointment details via `/update/<id>/`
   - Cancel appointment via `/delete/<id>/` (changes status to 'cancelled')

## Validations

The system includes comprehensive input validation to ensure data quality:

### Phone Number Validation
- Accepts multiple formats: +1-123-456-7890, (123) 456-7890, 123-456-7890, 1234567890
- Validates phone number length and format
- Returns user-friendly error message if invalid

### Date Validation
- Appointment date must be in the future
- Prevents booking for current or past dates
- Returns error message: "Appointment date must be in the future"

### Form Fields
- All fields (name, phone, disease, date) are required
- Error messages display if fields are empty or invalid
- Form values persist on the page when validation fails for easy correction

## Database

The project uses SQLite (`db.sqlite3`). To reset the database:

```bash
# Delete existing database
rm db.sqlite3

# Re-run migrations
python manage.py migrate

# Create new superuser
python manage.py createsuperuser
```

## Production Deployment

Before deploying to production:

1. Set `DEBUG = False` in `settings.py`
2. Configure `ALLOWED_HOSTS` in `settings.py`
3. Use a production database (PostgreSQL recommended)
4. Set a secure `SECRET_KEY`
5. Use environment variables for sensitive settings
6. Collect static files: `python manage.py collectstatic`

## Troubleshooting

**Issue: "No module named 'django'"**
- Ensure virtual environment is activated
- Run: `pip install django`

**Issue: Port 8000 already in use**
- Run: `python manage.py runserver 8001`

**Issue: Database migrations errors**
- Run: `python manage.py makemigrations`
- Then: `python manage.py migrate`

## Responsive Design & CSS

### CSS Files Organization

The project uses **separated, optimized CSS files** for better maintainability:

**1. `forms.css`** - Appointment booking/update forms
   - Form layouts and styling
   - Input fields and validation
   - Error message displays
   - Button styles
   - Responsive breakpoints for mobile (768px, 480px)
   - Dark mode support
   - Print styles

**2. `home.css`** - Home page landing
   - Header and hero section
   - Choice cards for role selection
   - Animations and transitions
   - Mobile-first responsive design
   - Accessibility features

### Responsive Breakpoints

- **Desktop**: 769px and above
- **Tablet**: 768px and below
- **Mobile**: 480px and below

### Features

✅ **Fully Responsive** - Works perfectly on all screen sizes
✅ **Mobile-First Design** - Optimized for phones first
✅ **Accessibility** - WCAG compliant, dark mode support, reduced motion support
✅ **Performance** - CSS variables, optimized animations
✅ **Print-Friendly** - Professional print styles included
✅ **Modern Design** - Gradients, shadows, smooth transitions

### CSS Variables

All colors and sizes use CSS custom properties for easy customization:

```css
--primary-color: #4682B4
--secondary-color: #FFA500
--success-color: #27AE60
--error-color: #C92A2A
--shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1)
--transition-normal: 0.3s ease
```



- **Django** 6.0.5 - Web framework
- **Django REST Framework** 3.17.1 - API framework
- **SQLite** - Database
- **HTML/CSS** - Frontend
- **Python** - Backend language

## License

This project is open source and available under the MIT License.
