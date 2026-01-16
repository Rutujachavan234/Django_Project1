# students/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Student


def home(request):
    # Default page → Register
    return redirect('register')


def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')

        # Validation
        if not all([full_name, email, mobile, password, cpassword]):
            messages.error(request, "All fields are required!")
            return redirect('register')

        if password != cpassword:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already registered! Please login.")
            return redirect('register')

        # Save student
        student = Student(
            full_name=full_name,
            email=email,
            mobile=mobile,
            password=make_password(password)
        )
        student.save()

        messages.success(request, "Registration successful! Please login.")
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            student = Student.objects.get(email=email)

            if check_password(password, student.password):
                # ✅ STORE DATA IN SESSION
                request.session['student_id'] = student.id
                request.session['student_name'] = student.full_name
                request.session['student_email'] = student.email

                return redirect('dashboard')
            else:
                messages.error(request, "Invalid password!")

        except Student.DoesNotExist:
            messages.error(request, "Email not registered!")

        return redirect('login')

    return render(request, 'login.html')


def dashboard(request):
    if not request.session.get('student_id'):
        return redirect('login')

    context = {
        'student_name': request.session.get('student_name'),
        'student_email': request.session.get('student_email'),
    }

    return render(request, 'dashboard.html', context)


def logout_view(request):
    request.session.flush()
    return redirect('login')
