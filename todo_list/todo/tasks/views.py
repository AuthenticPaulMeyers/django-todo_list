from django.shortcuts import render
from django.http import HttpResponseRedirect
from django import forms
from django.urls import reverse

class TaskForm(forms.Form):
    task = forms.CharField(label='New task', widget=forms.TextInput(attrs={"placeholder": "Create task"}))

# Create your views here.
def index(request):
    if "tasks" not in request.session:
        request.session["tasks"] = []

    return render(request, 'files/index.html', {
        "tasks": request.session["tasks"]
    })

def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.cleaned_data["task"]
            request.session["tasks"] += [task]
        return HttpResponseRedirect(reverse("tasks:index"))
    
    return render(request, 'files/create.html', {
        "title": "New task",
        "form": TaskForm()
    })

def remove_task(request, task):
    for todo in request.session["tasks"]:
        if task == todo:
            request.session["tasks"].remove(task)
            request.session.modified = True
    return HttpResponseRedirect(reverse("tasks:index"))
