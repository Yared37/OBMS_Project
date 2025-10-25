from django.contrib.auth.decorators import login_required
from .forms import ProfileUpdateForm
from user.forms import UserUpdateForm
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Project, Task
from .forms import ProjectForm, TaskForm





@login_required
def dashboard(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return JsonResponse({'success': True})
        else:
            # Send back form errors as JSON
            errors = {}
            errors.update(u_form.errors)
            errors.update(p_form.errors)
            return JsonResponse({'success': False, 'errors': errors})

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form,
    }
    return render(request, 'dashboard/base.html', context)



@login_required
def project_list(request):
    projects = Project.objects.filter(owner=request.user)
    return render(request, 'dashboard/project_list.html', {'projects': projects})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    tasks = project.tasks.all()
    return render(request, 'dashboard/project_detail.html', {'project': project, 'tasks': tasks})


@login_required
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'dashboard/project_form.html', {'form': form})


@login_required
def add_task(request, project_id):
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            return redirect('project_detail', pk=project_id)
    else:
        form = TaskForm()
    return render(request, 'dashboard/task_form.html', {'form': form, 'project': project})
