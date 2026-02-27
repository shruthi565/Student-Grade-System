from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, Count
from .models import Student
from .forms import StudentForm, MarkFormSet
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'classroom/home.html')

@login_required
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        formset = MarkFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            student = form.save()
            marks = formset.save(commit=False)

            for mark in marks:
                mark.student = student
                mark.save()

            return redirect('student_list')
    else:
        form = StudentForm()
        formset = MarkFormSet()

    return render(request, 'classroom/add_student.html', {
        'form': form,
        'formset': formset
    })


from django.db.models import Sum, Count

@login_required
def student_list(request):
    students = Student.objects.all().annotate(
        total_obtained=Sum('marks__score'),
        subject_count=Count('marks')
    )

    for student in students:
        if student.subject_count and student.total_obtained:
            student.total_marks = student.subject_count * 100
            student.percentage = (student.total_obtained / student.total_marks) * 100
        else:
            student.total_marks = 0
            student.percentage = 0

    return render(request, 'classroom/student_list.html', {
        'students': students
    })

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')