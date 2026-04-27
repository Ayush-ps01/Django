from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ExamFormSubmission
from .models import ExamForm


def login_view(request):
    """
    Student login page.
    Any valid Django user (active account with correct credentials) can log in.
    Credentials are created by the superuser via the Django Admin panel.
    """
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)

        if user is None:
            # Wrong credentials
            messages.error(request, 'Invalid username or password. Please try again.')

        elif not user.is_active:
            # Disabled account
            messages.error(request, 'Your account has been deactivated. Please contact your administrator.')

        else:
            # Valid credentials — allow login
            login(request, user)
            return redirect('dashboard')

    return render(request, 'students/login.html')


@login_required
def dashboard_view(request):
    """Student dashboard showing past submissions."""
    submissions = ExamForm.objects.filter(student=request.user)
    context = {
        'user': request.user,
        'submissions': submissions,
        'submission_count': submissions.count(),
    }
    return render(request, 'students/dashboard.html', context)


@login_required
def exam_form_view(request):
    """Fill exam form."""
    if request.method == 'POST':
        form = ExamFormSubmission(request.POST)
        if form.is_valid():
            exam_entry = form.save(commit=False)
            exam_entry.student = request.user
            exam_entry.save()
            messages.success(request, 'Exam form submitted successfully!')
            return redirect('success')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ExamFormSubmission()

    return render(request, 'students/exam_form.html', {'form': form})


@login_required
def success_view(request):
    """Success page after form submission."""
    latest = ExamForm.objects.filter(student=request.user).first()
    return render(request, 'students/success.html', {'submission': latest})


def logout_view(request):
    """Logout the student."""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')
