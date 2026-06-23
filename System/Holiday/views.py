from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Holiday
from .forms import HolidayForm

def addHoliday(request):
    if request.method == "POST":
        holiday_form = HolidayForm(request.POST)
        if holiday_form.is_valid():
            holiday_form.save()
            messages.success(request, "Holiday added successfully!")
            return redirect('list-holiday')
    else:
        holiday_form = HolidayForm()

    context = {
        'holidayForm': holiday_form,
    }
    return render(request, 'Holiday/add-holiday.html', context)

def listHoliday(request):
    holidays = Holiday.objects.all().order_by('start_date')
    context = {
        'holidays': holidays,
    }
    return render(request, 'Holiday/holiday-list.html', context)

def editHoliday(request, pk):
    holidayData = get_object_or_404(Holiday, pk=pk)
    if request.method == "POST":
        holiday_form = HolidayForm(request.POST, instance=holidayData)
        if holiday_form.is_valid():
            holiday_form.save()
            messages.success(request, "Holiday updated successfully!")
            return redirect('list-holiday')
        else:
            messages.error(request, "Please correct the errors.")
    else:
        holiday_form = HolidayForm(instance=holidayData)

    context = {
        'holidayForm': holiday_form,
        'holiday': holidayData,
    }
    return render(request, 'Holiday/edit-holiday.html', context)

def deleteHoliday(request, pk):
    holiday = get_object_or_404(Holiday, pk=pk)
    if request.method == "POST":
        holiday.delete()
        messages.success(request, "Holiday deleted successfully!")
        return redirect('list-holiday')
    return render(request, 'Holiday/delete-holiday.html', {'holiday': holiday})
