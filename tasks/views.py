from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class TaskListView(LoginRequiredMixin,TemplateView):
    model = None
    template_name = 'tasks/task_list.html'
    queryset= None

