from django.urls import path
from . import views
urlpatterns = [
    #localhost:8000/Todo/index
path("index/",views.index,name='index'),
#localhost:8000/Todo/login
path("login/",views.login_app,name='login'),
path("register/",views.register,name='register'),
path("home/",views.home,name='home'),
path("/add_todo",views.add_todo,name='add_todo'),
path("/view_todo",views.view_todo,name='view_todo'),


]



