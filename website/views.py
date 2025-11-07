from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Student, Teacher  # Import Student (singular), not Students

# Your existing functions (home, choose, welcome, admins, student_login, signup, student_logout, all_users)
def home(request):
    return render(request, 'home.html')

def choose(request):
    return render(request, 'choose.html')

def welcome(request):
    if not request.user.is_authenticated:
        return redirect("website:login")
    return render(request, "welcome.html")

def admins(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        if email == "musparali8@gmail.com" and password == "muspar@9600":
            return redirect("website:all_users")
        else:
            return render(request, "home.html")

    return render(request, "admins.html")

def student_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login Successful!")
            return redirect("website:welcome")
        else:
            messages.error(request, "Invalid Email or Password")

    return render(request, "student_login.html")

def signup(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if not email or not password or not confirm_password:
            messages.error(request, "All fields are required!")
            return redirect("website:signup")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("website:signup")

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("website:signup")

        user = User.objects.create_user(username=email, email=email, password=password)
        user.save()
        messages.success(request, "Signup successful! Please login.")
        return redirect("website:login")

    return render(request, "signup.html")

def student_logout(request):
    logout(request)
    return redirect("website:home")

def all_users(request):
    users = User.objects.all()
    return render(request, "all_users.html", {"users": users})

# Hardcoded teacher credentials
TEACHER_CREDENTIALS = {
    'teacher1': 'password123',
    'teacher2': 'password456',
    'teacher3': 'password789',
    'bala': 'bala123'
}

def teacher_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check against hardcoded credentials
        if username in TEACHER_CREDENTIALS and TEACHER_CREDENTIALS[username] == password:
            # Create or get user object
            user, created = User.objects.get_or_create(
                username=username,
                defaults={'is_staff': True}
            )
            if created:
                user.set_password(password)
                user.save()

            login(request, user)
            messages.success(request, f'Welcome {username}!')
            return redirect('website:teacher_dashboard')  # Add namespace
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'teacher_login.html')

@login_required
def teacher_dashboard(request):
    students = Student.objects.all().order_by('-created_at')  # Change to Student (singular)

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        students = students.filter(regno__icontains=search_query)

    return render(request, 'teacher_dashboard.html', {
        'students': students,
        'search_query': search_query
    })

@login_required
def welcome(request):
    # Get all students ordered by creation date (newest first)
    students = Student.objects.all().order_by('-created_at')

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        # Search by registration number, name, department, or year
        students = students.filter(
            Q(regno__icontains=search_query) |
            Q(name__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(year__icontains=search_query)
        )

    # Pass students to template
    return render(request, 'welcome.html', {
        'students': students,
        'search_query': search_query
    })



@login_required
def add_student(request):
    if request.method == 'POST':
        regno = request.POST.get('regno')
        name = request.POST.get('name')
        email = request.POST.get('email')
        department = request.POST.get('department')
        year = request.POST.get('year')

        # Check if regno already exists
        if Student.objects.filter(regno=regno).exists():  # Change to Student
            messages.error(request, 'Student with this registration number already exists!')
            return redirect('website:add_student')  # Add namespace

        # Check if email already exists
        if Student.objects.filter(email=email).exists():  # Change to Student
            messages.error(request, 'Student with this email already exists!')
            return redirect('website:add_student')  # Add namespace

        # Create new student
        student = Student.objects.create(  # Change to Student
            regno=regno,
            name=name,
            email=email,
            department=department,
            year=year
        )

        messages.success(request, 'Student added successfully!')
        return redirect('website:teacher_dashboard')  # Add namespace

    return render(request, 'add_student.html')

@login_required
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)  # Change to Student

    if request.method == 'POST':
        regno = request.POST.get('regno')
        name = request.POST.get('name')
        email = request.POST.get('email')
        department = request.POST.get('department')
        year = request.POST.get('year')

        # Check if regno already exists (excluding current student)
        if Student.objects.filter(regno=regno).exclude(id=student_id).exists():  # Change to Student
            messages.error(request, 'Another student with this registration number already exists!')
            return redirect('website:edit_student', student_id=student_id)  # Add namespace

        # Check if email already exists (excluding current student)
        if Student.objects.filter(email=email).exclude(id=student_id).exists():  # Change to Student
            messages.error(request, 'Another student with this email already exists!')
            return redirect('website:edit_student', student_id=student_id)  # Add namespace

        # Update student
        student.regno = regno
        student.name = name
        student.email = email
        student.department = department
        student.year = year
        student.save()

        messages.success(request, 'Student updated successfully!')
        return redirect('website:teacher_dashboard')  # Add namespace

    return render(request, 'edit_student.html', {'student': student})

@login_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)  # Change to Student

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('website:teacher_dashboard')  # Add namespace

    return render(request, 'delete_student.html', {'student': student})

def teacher_logout(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('website:teacher_login')  # Add namespace