from django.urls import path
from .import views
urlpatterns = [
    path('', views.home, name="home"),
    path('item/<int:id>', views.index, name="item"),
    path('create-todolist/', views.createTodolist, name="createTodolist"),
    path('register/', views.register, name="register"),
    path('login/', views.signinPage, name="login"),
    path('logout/', views.signout, name="logout"),
]