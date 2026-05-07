import data
from django.shortcuts import render, redirect

from globalapp.forms import StudentForm, CollegeForm
from globalapp.models import Student, College


# Create your views here.
def function1(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fun')

    return render(request, 'index.html', {'form': form})


def student_view(request):
    data = Student.objects.all()
    return render(request, 'stud_view.html', {'data': data})


def coll_add(request):
    form = CollegeForm()
    if request.method == 'POST':
        form = CollegeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('fun')

    return render(request, 'clg.html', {'form': form})


def student_view(request):
    data = Student.objects.all()
    return render(request, 'stud_view.html', {'data': data})


def student_edit(request, id):
    data = Student.objects.get(id=id)
    form = StudentForm(instance=data)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('stud_view')
    return render(request, 'stud.html', {'form': form})


def student_delete(request, id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('stud_view')

def college_update(request, id):
    data = College.objects.get(id=id)
    form = CollegeForm(instance=data)
    if request.method == 'POST':
        form = CollegeForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('coll_view')
    return render(request, 'asd.html', {'form': form})


def function3(request, id):
    data = College.objects.get(id=id)
    data.delete()
    return redirect('stud_view')
