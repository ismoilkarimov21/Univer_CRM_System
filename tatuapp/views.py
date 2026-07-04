from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import *
from . import services

def login_required_decorator(func):
    return login_required(func, login_url='login_page')


@login_required_decorator
def logout_page(request):
    logout(request)
    return redirect('login_page')


def login_page(request):
    if request.POST:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home_page')

    return render(request, 'login.html')


@login_required_decorator
def home_page(request):
    faculties = services.get_faculties()
    kafedras = services.get_kafedra()
    subjects = services.get_subjects()
    teachers = services.get_teachers()
    groups = services.get_groups()
    students = services.get_students()

    ctx = {
        'counts': {
            'faculties': len(faculties),
            'kafedras': len(kafedras),
            'subjects': len(subjects),
            'teachers': len(teachers),
            'groups': len(groups),
            'students': len(students),
        }
    }

    return render(request, 'index.html', ctx)

@login_required_decorator
def faculty_create(request):
    model = Faculty()
    form = FacultyForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('faculty_list')
    ctx = {
        "form": form
    }
    return render(request, 'faculty/form.html', ctx)


@login_required_decorator
def faculty_edit(request, pk):
    model = Faculty.objects.get(pk=pk)
    form = FacultyForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('faculty_list')
    ctx = {
        "model":model,
        "form":form
    }
    return render(request, 'faculty/form.html', ctx)


@login_required_decorator
def faculty_delete(request, pk):
    model = Faculty.objects.get(pk=pk)
    model.delete()
    return redirect('faculty_list')


@login_required_decorator
def faculty_list(request):
    faculties = services.get_faculties()
    print(faculties)
    ctx = {
        "faculties": faculties
    }
    return render(request, 'faculty/list.html', ctx)


# KAFEDRA
@login_required_decorator
def kafedra_create(request):
    model = Kafedra()
    form = KafedraForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('kafedra_list')
    ctx = {
        "form":form
    }
    return render(request, 'kafedra/form.html', ctx)


@login_required_decorator
def kafedra_edit(request, pk):
    model = Kafedra.objects.get(pk=pk)
    form = KafedraForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('kafedra_list')
    ctx = {
        "model":model,
        "form":form
    }
    return render(request, 'kafedra/form.html', ctx)


@login_required_decorator
def kafedra_delete(request, pk):
    model = Kafedra.objects.get(pk=pk)
    model.delete()
    return redirect('kafedra_list')


@login_required_decorator
def kafedra_list(request):
    kafedras = services.get_kafedra()
    ctx = {
        "kafedras":kafedras
    }
    return render(request, 'kafedra/list.html', ctx)


#  SUBJECTS
@login_required_decorator
def subjects_create(request):
    model = Subjects()
    form = SubjectsForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('subjects_list')
    ctx = {
        "form": form
    }
    return render(request, 'subjects/form.html', ctx)

@login_required_decorator
def subjects_edit(request, pk):
    model = Subjects.objects.get(pk=pk)
    form = SubjectsForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('kafedra_list')
    ctx = {
        "model": model,
        "form": form
    }
    return render(request, 'subjects/form.html', ctx)

@login_required_decorator
def subjects_delete(request, pk):
    model = Subjects.objects.get(pk=pk)
    model.delete()
    return redirect('subjects_list')

@login_required_decorator
def subjects_list(request):
    subjects = services.get_subjects()
    ctx = {
        "subjects": subjects
    }
    return render(request, 'subjects/list.html', ctx)


# TEACHERS
@login_required_decorator
def teachers_create(request):
    model = Teachers()
    form = TeachersForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('teachers_list')
    ctx = {
        "form": form
    }
    return render(request, 'teachers/form.html', ctx)

@login_required_decorator
def teachers_edit(request, pk):
    model = Teachers.objects.get(pk=pk)
    form = TeachersForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('teachers_list')
    ctx = {
        "model": model,
        "form": form
    }
    return render(request, 'teachers/form.html', ctx)

@login_required_decorator
def teachers_delete(request, pk):
    model = Teachers.objects.get(pk=pk)
    model.delete()
    return redirect('teachers_list')

@login_required_decorator
def teachers_list(request):
    teachers = services.get_teachers()
    ctx = {
        "teachers": teachers
    }
    return render(request, 'teachers/list.html', ctx)


# GROUPS
@login_required_decorator
def groups_create(request):
    model = Groups()
    form = GroupsForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('groups_list')
    ctx = {
        "form": form
    }
    return render(request, 'groups/form.html', ctx)

@login_required_decorator
def groups_edit(request, pk):
    model = Groups.objects.get(pk=pk)
    form = GroupsForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('groups_list')
    ctx = {
        "model": model,
        "form": form
    }
    return render(request, 'groups/form.html', ctx)

@login_required_decorator
def groups_delete(request, pk):
    model = Groups.objects.get(pk=pk)
    model.delete()
    return redirect('groups_list')

@login_required_decorator
def groups_list(request):
    groups = services.get_groups()
    ctx = {
        "groups": groups
    }
    return render(request, 'groups/list.html', ctx)


# STUDENTS
@login_required_decorator
def students_create(request):
    model = Students()
    form = StudentsForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('students_list')
    ctx = {
        "form": form
    }
    return render(request, 'students/form.html', ctx)

@login_required_decorator
def students_edit(request, pk):
    model = Students.objects.get(pk=pk)
    form = StudentsForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('students_list')
    ctx = {
        "model": model,
        "form": form
    }
    return render(request, 'students/form.html', ctx)

@login_required_decorator
def students_delete(request, pk):
    model = Students.objects.get(pk=pk)
    model.delete()
    return redirect('students_list')

@login_required_decorator
def students_list(request):
    students = services.get_students()
    ctx = {
        "students": students
    }
    return render(request, 'students/list.html', ctx)

