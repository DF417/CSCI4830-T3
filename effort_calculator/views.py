from django.http import HttpResponse
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import F, DateTimeField, ExpressionWrapper
from django.db.models.functions import Cast
from django_tables2 import RequestConfig, SingleTableView
from .tables import TasksTable, EditTable, TodoTable
from .forms import TaskForm
from .models import Tasks

def front_page(request):
    return render(request, "index.html")

def task_overview(request):
# shows currently active task info
    tasks = Tasks.objects.all() # stores all entries from table

    if request.method == "POST":
        form = TaskForm(request.POST) # matches fields in TaskForm with POST dict
        if form.is_valid():
            form.save()
            return redirect('task_overview')  # Redirect to the same page
    
    else:
        form = TaskForm() # creates empty form

    tasks = Tasks.objects.filter(completed=False)
    table = TasksTable(tasks)
    RequestConfig(request, paginate={"per_page": 10}).configure(table)

    # TODO: give sorted "menu"
    # TODO: switch to tables2

    return render(request, 'task_overview.html', {'form': form, 'table': table})

def task_list(request):
    # your todo list
    tasks = Tasks.objects.all()
    normal_tasks = tasks.filter(active=True)

    # priority_tasks = tasks.filter(urgency__gte=4.5) # urgency is not usable
    # normal_tasks = tasks.filter(urgency__lt=4.5)   # remove priority from normal tasks

    # priority_table = TodoTable(priority_tasks)
    normal_table = TodoTable(normal_tasks)

    RequestConfig(request, paginate={"per_page": 20}).configure(normal_table)
    # RequestConfig(request, paginate={"per_page": 20}).configure(priority_table)
    return render(request, 'task_list.html', {'normal_table': normal_table})

def task_edit(request):
# search and edit
    task_array = Tasks.objects.all()  # reads all entries
    
    name = request.GET.get("name", "").strip()
    if name:
        task_array = task_array.filter(name__icontains=name) # QuerySet filter: field__lookuptype=value
    
    effort = request.GET.get("effort", "").strip() 
    if effort:
        task_array = task_array.filter(effort=int(effort)) # TODO: <=, >=, <, >
    
    date = request.GET.get("due_date", "").strip() 
    if date:
        task_array = task_array.filter(due_date=date)    # TODO: time frame

    table = EditTable(task_array)
    RequestConfig(request, paginate={"per_page": 10}).configure(table)

    return render(request, "task_edit.html", {
        "table":table,
        "name_query":name,
        "effort_query":effort,
        "date_query":date,
    })
    
def bulk_edit(request):
    # TODO: select all
    if request.method == "POST":
        sel = request.POST.getlist("selection") # check ids
        action = request.POST.get("action") # button
        
        if action == "delete":
            Tasks.objects.filter(pk__in=sel).delete()
        elif action == "remove":
            Tasks.objects.filter(pk__in=sel).update(active=False)
        elif action == "incomplete":
            Tasks.objects.filter(pk__in=sel).update(completed=False)
            
        return redirect('task_edit')

def mark_complete(request):
    # TODO: select all
    if request.method == "POST":
        sel = request.POST.getlist("selection") # check ids
        done = Tasks.objects.filter(pk__in=sel)
        done.update(completed=True)
        done.update(active=False)
        return redirect('task_list')
        
def create_list(request):
    tasks = Tasks.objects.filter(completed=False)
    tasks.update(active=True)
    return redirect('task_list')

# def edit_task(request, task_id):
#     # Edit a specific task
#     task = get_object_or_404(Tasks, id=task_id) # gets specific entry from table

#     if request.method == "POST":
#         form = TaskForm(request.POST, instance=task) # refills entry with POST info
#         if form.is_valid(): # validation
#             form.save()
#             return redirect('task_overview') # back to list
#     else:
#         form = TaskForm(instance=task)

#     return render(request, 'task_edit.html', {'form': form, 'task': task})

# def task_list(request):
#     table = TasksTable(Tasks.objects.all())
#     if request.method == "POST":
#         pass
#     else:
#         RequestConfig(request, paginate={"per_page":10}).configure(table)
#     return render(request, "task_list.html", {"table":table})

# def delete_task(request, task_id):
#     # Delete a specific task
#     task = get_object_or_404(Tasks, id=task_id)
#     task.delete()
#     return redirect('task_overview')
