from django.shortcuts import render,redirect,get_object_or_404 ,reverse
from django.http import HttpResponse
from .models import Task
# Create your views here.

def view_todo_list(request):
    task=Task.objects.all().order_by("-created_at")
    return render(request,'todo/todo_list.html',{'task':task})
def add_todo(request):
    if request.method=="POST":
        title=request.POST.get("title","").strip()
        description=request.POST.get("description","").strip()
        if title:
            Task.objects.create(title=title,description=description)
            return redirect('todo:todo_list')
        else:
            error="Title cannot be empty."
            return render(request,'todo/task_form.html',{'error':error})
    return render(request,"todo/task_form.html")
def edit_todo(request,id):
    task=get_object_or_404(Task,id=id)
    if request.method=='POST':
        title=request.POST.get('title','').strip()
        description=request.POST.get('description').strip()
        completed=request.POST.get("completed")=='on'
        if title:
            task.title=title
            task.description=description
            task.completed= completed
            task.save()
            return redirect(reverse('todo:todo_list'))
        else:
            error="Title cannot be empty"
            return render(request,'todo/todo_list.html',{"error":error,"task":task})
    return render(request,'todo/task_form.html',{"task":task})
def delete_todo(request,id):
    task=get_object_or_404(Task,id=id)
    if request.method=='POST':
        task.delete()
        return redirect('todo:todo_list')
    return render(request,'todo/task_confirm_delete.html',{"task":task})


def toggle_todo(request,id):
    task=get_object_or_404(Task,id=id)
    if request.method=='POST':
        task.completed=not task.completed
        task.save()
    return redirect('todo:todo_list')