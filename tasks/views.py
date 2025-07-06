from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView

# Create your views here.

class TaskListView(TemplateView):
    model = None
    template_name = 'tasks/task_list.html'
    queryset= None

