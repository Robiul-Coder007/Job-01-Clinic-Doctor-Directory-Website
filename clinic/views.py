from django.http import Http404
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from .data import DOCTORS, DEPARTMENTS

def home(request):
    available_count = sum(1 for d in DOCTORS if d['available'])
    context = {
        'page': 'Home - Green Life Clinic',
        'total_doctors': len(DOCTORS),
        'available_count': available_count,
        'departments': DEPARTMENTS,
        'featured_doctors': DOCTORS[:2],
    }
    return render(request, 'clinic/home.html', context)

def doctor_list(request):
    search = request.GET.get('s', '').strip()
    doctors = DOCTORS

    if search:
        doctors = [
            d for d in DOCTORS
            if search.lower() in d['name'].lower()
            or search.lower() in d['specialization'].lower()
        ]

    context = {
        'page': 'Doctors - Green Life Clinic',
        'doctors': doctors,
        'query': search,
        'departments': DEPARTMENTS,
    }
    return render(request, 'clinic/doctor_list.html', context)

def department_doctors(request, dept_name):
    doctors = [d for d in DOCTORS if d['department'].lower() == dept_name.lower()]
    context = {
        'page': f'{dept_name} - Green Life Clinic',
        'dept_name': dept_name,
        'doctors': doctors,
        'departments': DEPARTMENTS,
    }
    return render(request, 'clinic/department.html', context)

def doctor_detail(request, doctor_id):
    doctor = next((d for d in DOCTORS if d['id'] == doctor_id), None)
    if doctor is None:
        raise Http404("Doctor not found.")
    context = {
        'page': f'{doctor["name"]} - Green Life Clinic',
        'doctor': doctor,
        'departments': DEPARTMENTS,
    }
    return render(request, 'clinic/doctor_detail.html', context)

@require_http_methods(["GET", "POST"])
def enquiry(request):
    submitted = False
    error = None
    form_data = {}

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        doctor_name = request.POST.get('doctor', '').strip()
        message = request.POST.get('message', '').strip()

        form_data = {'name': name, 'email': email, 'doctor': doctor_name, 'message': message}

        if not name or not email or not message:
            error = "Please fill in all required fields (Name, Email, and Message)."
        else:
            submitted = True

    context = {
        'page': 'Enquiry - Green Life Clinic',
        'doctors': DOCTORS,
        'departments': DEPARTMENTS,
        'submitted': submitted,
        'error': error,
        'form_data': form_data,
    }
    return render(request, 'clinic/enquiry.html', context)

def about(request):
    return render(request, 'clinic/about.html', {'page': 'About - Green Life Clinic','departments': DEPARTMENTS})