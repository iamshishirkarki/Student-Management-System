from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Subject
from .forms import SubjectForm


def addSubject(request):
    if request.method == "POST":
        subject_form = SubjectForm(request.POST)

        if subject_form.is_valid():
            subject_form.save()
            messages.success(request, "Subject saved successfully!")
            return redirect('list-subject')

    else:
        subject_form = SubjectForm()

    context = {
        'subjectForm': subject_form,
    }
    return render(request, 'Subject/add-subject.html', context)


def listSubject(request):
    subjects = Subject.objects.all()

    context = {
        'subjects': subjects,
    }
    return render(request, 'Subject/subjects-list.html', context)


def editSubject(request, slug):
    subjectData = get_object_or_404(Subject, slug=slug)

    if request.method == "POST":
        subject_form = SubjectForm(request.POST, instance=subjectData)

        if subject_form.is_valid():
            subject_form.save()
            messages.success(request, "Subject updated successfully!")
            return redirect('list-subject')
        else:
            print(subject_form.errors)
            messages.error(request, "Please correct the errors.")

    else:
        subject_form = SubjectForm(instance=subjectData)

    context = {
        'subjectForm': subject_form,
        'subject': subjectData,
    }
    return render(request, 'Subject/edit-subject.html', context)


def deleteSubject(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    if request.method == "POST":
        subject.delete()
        return redirect('list-subject')

    return render(request, 'Subject/delete-subject.html', {'subject': subject})
