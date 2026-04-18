from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.http import HttpResponse
# Create your views here.

def task_list(request): 
    filter = request.GET.get('filter')
    if filter == 'success': 
        tasks = Task.objects.filter(status=True)
    elif filter == 'pending':
        tasks = Task.objects.filter(status=False)
    else:
        tasks = Task.objects.all()

    return render(request, 'task/task_list.html', {'tasks':tasks})

def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        discription = request.POST.get('discription')
        Task.objects.create(title=title, discription=discription)

    return redirect('task_list')

def update_task(request, id):

    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        title = request.POST.get('title')
        discription = request.POST.get('discription')
        task.title = title
        task.discription = discription
        task.save()
        return redirect('task_list')
    return render(request, 'task/update.html', {'task':task})

def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('task_list')

def toggle_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.status = not task.status
    task.save()
    return redirect('task_list')

