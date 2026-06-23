from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Exam
from .forms import ExamForm


def addExam(request):
    if request.method == "POST":
        exam_form = ExamForm(request.POST)

        if exam_form.is_valid():
            exam_form.save()
            messages.success(request, "Exam added successfully!")
            return redirect('list-exam')

    else:
        exam_form = ExamForm()

    context = {
        'examForm': exam_form,
    }
    return render(request, 'Exam/add-exam.html', context)


def listExam(request):
    exams = Exam.objects.select_related('subject').all().order_by('exam_date')

    context = {
        'exams': exams,
    }
    return render(request, 'Exam/exam-list.html', context)


def editExam(request, pk):
    examData = get_object_or_404(Exam, pk=pk)

    if request.method == "POST":
        exam_form = ExamForm(request.POST, instance=examData)

        if exam_form.is_valid():
            exam_form.save()
            messages.success(request, "Exam updated successfully!")
            return redirect('list-exam')
        else:
            print(exam_form.errors)
            messages.error(request, "Please correct the errors.")

    else:
        exam_form = ExamForm(instance=examData)

    context = {
        'examForm': exam_form,
        'exam': examData,
    }
    return render(request, 'Exam/edit-exam.html', context)


def deleteExam(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    if request.method == "POST":
        exam.delete()
        return redirect('list-exam')

    return render(request, 'Exam/delete-exam.html', {'exam': exam})
