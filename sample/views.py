from django.shortcuts import render, redirect
from .forms import *

# Create your views here.


def index(request):
    # people = [{'Name' : 'Shifil', "Age" : 28},
    # {'Name' : 'Shizl', "Age" : 29}]
    people = Person.objects.all()
    return render(request, 'indexx.html', {'Person' : people})


# def student(request):
#     if request.method == 'POST':
#         form = StudentForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('student_list')
#         else:
#             form = StudentForm()
#             return render(request, 'student.html', {'form':form})


def student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'student.html', {'form':form})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'student': students})