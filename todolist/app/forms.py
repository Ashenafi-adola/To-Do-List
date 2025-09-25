from django.forms import ModelForm
from .models import Todolist, List
class TodolistForm(ModelForm):
    class Meta:
        model = Todolist
        fields = '__all__'
        exclude = ['date','owner']


class ListForm(ModelForm):
    class Meta:
        model = List
        fields = '__all__'