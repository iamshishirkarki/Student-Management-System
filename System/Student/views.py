from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Parent, Student
from ClassRoutine.models import DailyRoutine
from Holiday.models import Holiday
from .forms import StudentForm, ParentForm
from django.db import transaction

def addStudent(request):
    if request.user.is_authenticated and request.user.is_student:
        if hasattr(request.user, 'student_profile') and request.user.student_profile is not None:
            messages.info(request, "You have already completed your profile. You can only edit it now.")
            return redirect('edit-student', slug=request.user.student_profile.slug)

    if request.method == "POST":
        student_form= StudentForm(request.POST, request.FILES)
        parent_form= ParentForm(request.POST)

        if student_form.is_valid() and parent_form.is_valid():
            with transaction.atomic():
                parent= parent_form.save()
                
                student= student_form.save(commit= False)
                student.parent= parent

                if request.user.is_authenticated and request.user.is_student:
                    student.user = request.user

                student.save()
            
            messages.success(request, "Profile added successfully!")
            if request.user.is_authenticated and request.user.is_student:
                return redirect('edit-student', slug=student.slug)
            return redirect('list-student')
    else:
        parent_form= ParentForm()
        student_form= StudentForm()
    
    context= {
        'studentForm': student_form,
        'parentForm': parent_form,
    }

    return render(request, 'Student/add-student.html', context)

def listStudent(request):
    students= Student.objects.select_related('parent').all()

    context= {
        'students': students,
    }
    return render(request, 'Student/students-list.html', context)
    
def viewStudent(request, slug):
    student= get_object_or_404(Student.objects.select_related('parent'), slug=slug)
    context= {
        'student': student,
    }
    return render(request, 'Student/student-details.html', context)
    
def editStudent(request, slug):
    if request.user.is_authenticated and request.user.is_student:
        if not hasattr(request.user, 'student_profile') or request.user.student_profile.slug != slug:
            messages.error(request, "You are not authorized to edit this profile.")
            if hasattr(request.user, 'student_profile'):
                return redirect('edit-student', slug=request.user.student_profile.slug)
            return redirect('add-student')

    studentData= get_object_or_404(Student, slug=slug)
    parentData= studentData.parent

    if request.method == "POST":
        student_form= StudentForm(request.POST, request.FILES ,instance= studentData)
        parent_form= ParentForm(request.POST, instance= parentData)

        if student_form.is_valid() and parent_form.is_valid():
            with transaction.atomic():
                student_form.save()
                parent_form.save()
            
            messages.success(request, 'Profile updated successfully!')
            if request.user.is_authenticated and request.user.is_student:
                return redirect('edit-student', slug=studentData.slug)
            return redirect('list-student')
        else:
            messages.error(request, "Please correct the errors.")
        
    else:
        student_form= StudentForm(instance= studentData)
        parent_form= ParentForm(instance= parentData)
    
    context= {
        'studentForm': student_form,
        'parentForm': parent_form,
        'student': studentData,
    }

    return render(request, 'Student/edit-student.html', context)
    
def deleteData(request, slug):
    student = get_object_or_404(Student, slug=slug)
    if request.method == "POST":
        parent= student.parent
        parent.delete()
        return redirect('list-student')

    return render(request, 'Student/delete.html', {'student': student})

def studentDashboard(request):
    routines = DailyRoutine.objects.all().order_by('day', 'start_time')
    holidays = Holiday.objects.all().order_by('-start_date')
    
    context = {
        'routines': routines,
        'holidays': holidays,
        'routine_count': routines.count(),
        'holiday_count': holidays.count(),
    }
    return render(request, 'Student/student-dashboard.html', context)