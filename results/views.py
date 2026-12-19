from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from .models import AdminUser, StudentResult


# ── LOGIN ──────────────────────────────────────────────
def login_view(request):
    error = ''
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = AdminUser.objects.filter(username=username).first()
        if user and user.check_password(password):
            request.session.cycle_key()  # new session id after login
            request.session['admin'] = username
            return redirect('dashboard')
        if user is None:
            make_password(password)  # same work as a real check, so timing doesn't reveal usernames
        error = 'Invalid username or password!'
    return render(request, 'results/login.html', {'error': error})


# ── LOGOUT ─────────────────────────────────────────────
def logout_view(request):
    request.session.flush()
    return redirect('login')


# ── DASHBOARD ──────────────────────────────────────────
def dashboard_view(request):
    if not request.session.get('admin'):
        return redirect('login')
    return render(request, 'results/dashboard.html')


# ── ADD STUDENT ────────────────────────────────────────
def add_student(request):
    if not request.session.get('admin'):
        return redirect('login')

    if request.method == 'POST':
        student_name    = request.POST['student_name']
        date_of_birth   = request.POST['date_of_birth']
        register_number = request.POST['register_number']
        tamil_marks     = int(request.POST['tamil_marks'])
        english_marks   = int(request.POST['english_marks'])
        maths_marks     = int(request.POST['maths_marks'])
        physics_marks   = int(request.POST['physics_marks'])
        chemistry_marks = int(request.POST['chemistry_marks'])
        biology_marks   = int(request.POST['biology_marks'])

        # Check duplicate register number
        if StudentResult.objects.filter(register_number=register_number).exists():
            return render(request, 'results/add_student.html', {
                'error': 'Register number already exists!'
            })

        StudentResult.objects.create(
            student_name    = student_name,
            date_of_birth   = date_of_birth,
            register_number = register_number,
            tamil_marks     = tamil_marks,
            english_marks   = english_marks,
            maths_marks     = maths_marks,
            physics_marks   = physics_marks,
            chemistry_marks = chemistry_marks,
            biology_marks   = biology_marks,
        )
        return redirect('dashboard_saved')

    return render(request, 'results/add_student.html')


# ── DASHBOARD AFTER SAVE ───────────────────────────────
def dashboard_saved(request):
    if not request.session.get('admin'):
        return redirect('login')
    return render(request, 'results/dashboard_saved.html')


# ── VIEW ALL STUDENTS ──────────────────────────────────
def view_all_students(request):
    if not request.session.get('admin'):
        return redirect('login')
    students = StudentResult.objects.all()
    return render(request, 'results/view_all.html', {'students': students})


# ── STUDENT RESULT PAGE (for students) ────────────────
def student_result_search(request):
    return render(request, 'results/result_search.html')


def student_result_view(request):
    # This page only makes sense after submitting the search form
    if request.method != 'POST':
        return redirect('result_search')

    error = ''
    student = None
    if request.method == 'POST':
        register_number = request.POST['register_number']
        date_of_birth   = request.POST['date_of_birth']
        try:
            student = StudentResult.objects.get(
                register_number=register_number,
                date_of_birth=date_of_birth
            )
        except StudentResult.DoesNotExist:
            error = 'No record found! Check Register Number and Date of Birth.'
    return render(request, 'results/result_view.html', {
        'student': student,
        'error': error
    })
