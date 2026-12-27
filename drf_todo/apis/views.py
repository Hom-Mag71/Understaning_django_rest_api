from rest_framework import viewsets

from rest_framework import generics

# Create your views here.
from todos import models
from .serializers import TodoSerializers


class TodoViewSet(viewsets.ModelViewSet):
    queryset = models.Todo.objects.all()
    serializer_class = TodoSerializers