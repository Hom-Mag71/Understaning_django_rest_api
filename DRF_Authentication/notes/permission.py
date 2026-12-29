from rest_framework import permissions
from rest_framework.permissions import BasePermission


class IsOwnerOrReadOnly(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        return obj.owner == request.user


class IsAdminEditorOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return request.user.is_authenticated

        if not request.user.is_authenticated:
            return False

        role = request.user.userprofile.role

        return role in ['admin', 'editor']

    def has_object_permission(self, request, view, obj):

        if request.user.userprofile.role == 'admin':
            return True

        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True

        return obj.owner == request.user