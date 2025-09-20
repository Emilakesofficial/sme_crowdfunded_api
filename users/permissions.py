from rest_framework.permissions import IsAdminUser, IsAuthenticated
from django.template.context_processors import request
from rest_framework import permissions

class IsAdminOrRegulator(permissions.BasePermission):
    """ Custom permission to allow only ADMIN OR REGULATOR ROLES"""
    def has_permission(self, request, view):
        return(
            request.user.is_authenticated and request.user.role in ["ADMIN", "REGULATOR"]
        )