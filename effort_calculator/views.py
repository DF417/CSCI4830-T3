from django.http import HttpResponse
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from .forms import TaskForm
from .models import Tasks

def task_list(request):
    # list all tasks
    tasks = Tasks.objects.all() # stores all entries from table

    if request.method == "POST":
        form = TaskForm(request.POST) # matches fields in ScoreForm with POST dict
        if form.is_valid():
            form.save()
            return redirect('task_list')  # Redirect to the same page
    else:
        form = TaskForm() # creates empty form

    return render(request, 'task_list.html', {'form': form, 'tasks': tasks})

def edit_task(request, task_id):
    # Edit a specific task
    task = get_object_or_404(Tasks, id=task_id) # gets specific entry from table

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task) # refills entry with POST info
        if form.is_valid(): # validation
            form.save()
            return redirect('task_list') # back to list
    else:
        form = TaskForm(instance=task)

    return render(request, 'task_edit.html', {'form': form, 'task': task})

def delete_task(request, task_id):
    # Delete a specific task
    task = get_object_or_404(Tasks, id=task_id)
    task.delete()
    return redirect('task_list')

def front_page(request):
    return render(request, "index.html")
    # return render(request, "index_css.html")