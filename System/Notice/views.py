from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Notice
from .forms import NoticeForm

def listNotice(request):
    notices = Notice.objects.all().order_by('-date_posted')
    context = {'notices': notices}
    return render(request, 'Notice/notice-list.html', context)

def addNotice(request):
    if not request.user.is_authenticated or not request.user.is_admin:
        messages.error(request, "You are not authorized to view this page.")
        return redirect('list-notice')

    if request.method == "POST":
        form = NoticeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Notice added successfully!")
            return redirect('list-notice')
        else:
            messages.error(request, "Please correct the errors.")
    else:
        form = NoticeForm()
        
    context = {'form': form}
    return render(request, 'Notice/add-notice.html', context)

def editNotice(request, slug):
    if not request.user.is_authenticated or not request.user.is_admin:
        messages.error(request, "You are not authorized to view this page.")
        return redirect('list-notice')

    notice = get_object_or_404(Notice, slug=slug)
    
    if request.method == "POST":
        form = NoticeForm(request.POST, instance=notice)
        if form.is_valid():
            form.save()
            messages.success(request, "Notice updated successfully!")
            return redirect('list-notice')
        else:
            messages.error(request, "Please correct the errors.")
    else:
        form = NoticeForm(instance=notice)
        
    context = {'form': form, 'notice': notice}
    return render(request, 'Notice/edit-notice.html', context)

def deleteNotice(request, slug):
    if not request.user.is_authenticated or not request.user.is_admin:
        messages.error(request, "You are not authorized to view this page.")
        return redirect('list-notice')

    notice = get_object_or_404(Notice, slug=slug)
    
    if request.method == "POST":
        notice.delete()
        messages.success(request, "Notice deleted successfully!")
        return redirect('list-notice')
        
    context = {'notice': notice}
    return render(request, 'Notice/delete-notice.html', context)
