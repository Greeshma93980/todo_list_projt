from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    return render(request,"index.html")
def login_app(request):
    if request.method=="POST":
        emailid=request.POST.get("emailid")
        password=request.POST.get("password")
        user=authenticate(request,username=emailid,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            return render(request,"login.html",{'error':"invalid user"})
    return render(request,"login.html")
@login_required
def home(request):
    return render(request,"home.html")
@login_required
def add_todo(request):
    return render(request,"add_todo.html")

@login_required
def view_todo(request):
    return render(request,"view_todo.html")
def register(request):
    if request.method=="POST":
        name=request.POST.get("name")
        emailid=request.POST.get("emailid")
        password=request.POST.get("password")
        cpassword=request.POST.get("cpassword")
        if password!=cpassword:
            return render(request,"register.html",{'error':"password mismatch"})
        if User.objects.filter(username=emailid).exists():
            return render(request,"register.html",{'error':'email already exists'})
        user=User.objects.create_user(username=emailid,
                                      email=emailid,password=password,first_name=name)
    
        login(request,user)
        return redirect('home')
    return render(request,"register.html")