from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import DailyRoutine
from .forms import RoutineForm

def addRoutine(request):
    if request.method == "POST":
        routine_form = RoutineForm(request.POST)
        if routine_form.is_valid():
            routine_form.save()
            messages.success(request, "Class routine added successfully!")
            return redirect('list-routine')
    else:
        routine_form = RoutineForm()

    context = {
        'routineForm': routine_form,
    }
    return render(request, 'ClassRoutine/add-routine.html', context)

def listRoutine(request):
    routines = DailyRoutine.objects.select_related('subject').all().order_by('day', 'start_time')
    context = {
        'routines': routines,
    }
    return render(request, 'ClassRoutine/routine-list.html', context)

def editRoutine(request, pk):
    routineData = get_object_or_404(DailyRoutine, pk=pk)
    if request.method == "POST":
        routine_form = RoutineForm(request.POST, instance=routineData)
        if routine_form.is_valid():
            routine_form.save()
            messages.success(request, "Class routine updated successfully!")
            return redirect('list-routine')
        else:
            messages.error(request, "Please correct the errors.")
    else:
        routine_form = RoutineForm(instance=routineData)

    context = {
        'routineForm': routine_form,
        'routine': routineData,
    }
    return render(request, 'ClassRoutine/edit-routine.html', context)

def deleteRoutine(request, pk):
    routine = get_object_or_404(DailyRoutine, pk=pk)
    if request.method == "POST":
        routine.delete()
        return redirect('list-routine')
    return render(request, 'ClassRoutine/delete-routine.html', {'routine': routine})
