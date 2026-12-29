from django.shortcuts import render

import notes
from .models import Note
from rest_framework import generics, permissions
from .serializers import NoteSerializer
from .permission import IsOwnerOrReadOnly, IsAdminEditorOrReadOnly
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import CursorPagination

class NoteCursorPagination(CursorPagination):
    page_size = 5
    ordering = '-created_at'

# Create your views here.
class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminEditorOrReadOnly]
    throttle_scope = 'notes'

    pagination_class = NoteCursorPagination

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'created_at']
    filterset_fields = ['title']

    def get_queryset(self):
        user = self.request.user
        if user.userprofile.role == 'admin':
            return Note.objects.all()
        return Note.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminEditorOrReadOnly]
    
    def get_queryset(self):
        user = self.request.user

        if user.userprofile.role == 'admin':
            return Note.objects.all()

        return Note.objects.filter(owner=user)