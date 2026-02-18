from django.urls import path
from . import views

urlpatterns = [
    path('project/<slug:slug>/questionnaire/', views.questionnaire_view, name='project_questionnaire'),
    path('project/<slug:slug>/results/<int:pk>/', views.results_view, name='project_results'),

]
