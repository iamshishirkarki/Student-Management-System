from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.utils.crypto import get_random_string
from .models import CustomUser, PasswordResetRequest


# ---------------- SIGNUP ----------------
def signup(request):
    if request.method == "POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password = request.POST['password']

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return redirect('signup')

        user = CustomUser.objects.create_user(
            username=email,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,
        )

        user.is_student = True

        user.save()

        login(request, user)
        messages.success(request, 'Signup Successfully!')
        return redirect('index')

    return render(request, 'authentication/register.html')

# ---------------- LOGIN ----------------
def login_view(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        account = CustomUser.objects.filter(email=email).first()
        if account:
            user = authenticate(
                request,
                username=account.username,
                password=password,
            )
        else:
            user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'Login Successful!')

            if user.is_superuser or user.is_staff or getattr(user, 'is_admin', False):
                return redirect("student-dashboard")
            elif getattr(user, 'is_teacher', False):
                return redirect("teacher_dashboard")
            elif getattr(user, 'is_student', False):
                return redirect("student-dashboard")
            else:
                return redirect("index")

        else:
            messages.error(request, "Invalid email or password")

    return render(request, "authentication/login.html")


# ---------------- FORGOT PASSWORD ----------------
def forgot_password(request):
    if request.method == "POST":
        email = request.POST['email']
        user = CustomUser.objects.filter(email=email).first()

        if user:
            token = get_random_string(32)
            reset_request = PasswordResetRequest.objects.create(
                user=user,
                email=email,
                token=token
            )
            reset_request.send_reset_email()
            messages.success(request, 'Reset link sent to your email')
        else:
            messages.error(request, 'Email not found')

    return render(request, 'authentication/forgot-password.html')


# ---------------- RESET PASSWORD ----------------
def reset_password(request, token):
    reset_request = PasswordResetRequest.objects.filter(token=token).first()

    if not reset_request or not reset_request.is_valid():
        messages.error(request, "Invalid or expired reset link")
        return redirect('index')

    if request.method == "POST":
        new_password = request.POST['new_password']

        reset_request.user.set_password(new_password)
        reset_request.user.save()

        messages.success(request, 'Password reset successfully')
        return redirect('login')

    return render(request, 'authentication/reset-password.html', {'token': token})


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')