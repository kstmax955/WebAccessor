from django.shortcuts import render, redirect, get_object_or_404
from .forms import QuestionnaireForm
from .models import Questionnaire
from projects.models import Projects
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
# Create your views here.

@login_required
def questionnaire_view(request, slug):
    project = get_object_or_404(Projects, slug=slug, user=request.user)
    if request.method == "POST":
        form = QuestionnaireForm(request.POST)
        if form.is_valid():
            questionnaire = form.save(commit=False)
            questionnaire.project = project  # Attach the project!
            questionnaire.save()
            return redirect('project_results', slug=slug, pk=questionnaire.pk)
    else:
        form = QuestionnaireForm()
    return render(request, 'questionnaire.html', {'form': form, 'project': project})

@login_required
def results_view(request, slug, pk):
    project = get_object_or_404(Projects, slug=slug, user=request.user)
    current_results = get_object_or_404(Questionnaire, pk=pk, project=project)
    previous_results = project.questionnaires.exclude(pk=pk).order_by('-created_at')
    return render(request, 'results.html', {
        'project': project,
        'current_results': current_results,
        'previous_results': previous_results,
    })

