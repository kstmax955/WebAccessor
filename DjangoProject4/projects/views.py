from django.shortcuts import render, redirect
from .models import Projects
from django.contrib.auth.decorators import login_required
from .forms import ProjectForm
from django.shortcuts import get_object_or_404
from django.db import IntegrityError
from django.utils import timezone
# Create your views here.

@login_required
def project_detail(request, slug):
    project =  get_object_or_404(Projects, slug=slug, user=request.user)
    return render(request, 'project_detail.html', {'project': project})
@login_required
def project_list(request):
    projects = Projects.objects.filter(user=request.user).order_by('-date_created')
    return render(request, 'project_list.html', {'projects': projects})
@login_required
def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.user = request.user
            try:
                project.save()
                return redirect('project_list')
            except IntegrityError:
                form.add_error('title', "You already have a project with this title.")
        # If not valid, or if IntegrityError, fall through to re-render form with errors.
    else:
        form = ProjectForm()
    return render(request, 'project_form.html', {'form': form})

