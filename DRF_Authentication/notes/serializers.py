from rest_framework import serializers
from .models import Note
from rest_framework.permissions import BasePermission

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = '__all__' 
        read_only_fields = ['user']


