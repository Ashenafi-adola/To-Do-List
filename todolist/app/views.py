from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .forms import TodolistForm,ListForm
from .models import Todolist,List
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from datetime import date
from django.contrib.auth.forms import UserCreationForm

def register(request):
    form = UserCreationForm()
    page = "signup"
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            print("User is created")
            login(request,user)
            return redirect("home")
    context = {
        "form":form,
        "page":page,
    }
    return render(request, 'app/sign_up-sign_in.html', context)

def signinPage(request):
    page = "signin"
    if request.method == "POST":
        username = request.POST.get('username').lower()
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        print("NO")
        if user is not None:
            print("YOU can login")
            login(request, user)
            return redirect('home')
        else:
            print("NO user found")
    context = {
        "page":page,
    }
    return render(request, 'app/sign_up-sign_in.html', context)

def signout(request):
    logout(request)
    return redirect('login')

@login_required(login_url="login/")
def home(request):
    All_To_Do_List = Todolist.objects.filter(owner=request.user)
    context = {
        "ToDoList":All_To_Do_List,
    }
    return render(request,'app/home.html',context)

@login_required(login_url="login/")
def index(request,id):
    todo = Todolist.objects.get(id=id)
    All_To_Do_List = Todolist.objects.filter(owner=request.user)
    if request.method == "POST":
        if request.POST.get("save"):
            for i in todo.list_set.all():
                if request.POST.get("c"+str(i.id)) == "clicked":
                    i.complete = True 
                else:
                    i.complete = False
                i.save()
        elif request.POST.get("delete"):
            todo.delete()
            return redirect('home')
        elif request.POST.get("addnew"):
            if request.POST.get("newitem") != '':
                new = List(todolist=todo,title=request.POST.get("newitem"), complete=False)
                new.save()
    context = {
        "ToDoList":All_To_Do_List,
        "lists":todo.list_set.all(),
        "todo":todo
    }
    return render(request,'app/items.html',context)

@login_required(login_url="login/")
def createTodolist(request):
    form = TodolistForm()
    if request.method == 'POST':
        print(request.POST)
        form = TodolistForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.date = date.today()
            todo.owner = request.user
            todo.save()
            return redirect('home')
    context = {
        'form':form
        
    }
    return render(request, 'app/create_todolist.html',context)
