from django.shortcuts import redirect

def index(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'is_admin') and request.user.is_admin:
            return redirect('student-dashboard')
        elif hasattr(request.user, 'is_teacher') and request.user.is_teacher:
            return redirect('teacher_dashboard')
        elif hasattr(request.user, 'is_student') and request.user.is_student:
            return redirect('student-dashboard')
    return redirect('login')