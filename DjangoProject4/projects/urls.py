from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_project, name='create_project'),

    path('projectlist/', views.project_list, name='project_list'),
    path('project/<slug:slug>/', views.project_detail, name='project_detail')



]