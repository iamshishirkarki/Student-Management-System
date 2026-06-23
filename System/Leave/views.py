from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import LeaveApplication
from .forms import LeaveApplicationForm


def addLeave(request):
    if request.method == "POST":
        leave_form = LeaveApplicationForm(request.POST)

        if leave_form.is_valid():
            leave_form.save()
            messages.success(request, "Leave application submitted successfully!")
            return redirect('list-leave')

    else:
        leave_form = LeaveApplicationForm()

    context = {
        'leaveForm': leave_form,
    }
    return render(request, 'Leave/add-leave.html', context)


def listLeave(request):
    leaves = LeaveApplication.objects.all().order_by('-applied_on')

    context = {
        'leaves': leaves,
    }
    return render(request, 'Leave/leave-list.html', context)

def editLeave(request, pk):
    leaveData = get_object_or_404(LeaveApplication, pk=pk)
    if request.method == "POST":
        leave_form = LeaveApplicationForm(request.POST, instance=leaveData)
        if leave_form.is_valid():
            leave_form.save()
            messages.success(request, "Leave application updated successfully!")
            return redirect('list-leave')
        else:
            messages.error(request, "Please correct the errors.")
    else:
        leave_form = LeaveApplicationForm(instance=leaveData)

    context = {
        'leaveForm': leave_form,
        'leave': leaveData,
    }
    return render(request, 'Leave/edit-leave.html', context)

def deleteLeave(request, pk):
    leave = get_object_or_404(LeaveApplication, pk=pk)
    if request.method == "POST":
        leave.delete()
        messages.success(request, "Leave application deleted successfully!")
        return redirect('list-leave')
    return render(request, 'Leave/delete-leave.html', {'leave': leave})



