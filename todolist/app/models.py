from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Todolist(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    def __str__(self):
        return self.name

class List(models.Model):
    todolist = models.ForeignKey(Todolist, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    complete = models.BooleanField(default=False)

    def __str__(self):
        return self.title