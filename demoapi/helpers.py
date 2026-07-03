# books/pagination.py

from rest_framework.pagination import PageNumberPagination

from rest_framework.permissions import BasePermission
from rest_framework.permissions import SAFE_METHODS

class CustomPagination(PageNumberPagination):
    page_size = 2                  
    page_size_query_param = None   
    max_page_size = 5

class IsAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        # Allow GET, HEAD, OPTIONS
        if request.method in SAFE_METHODS:
            return True

        # Only admin can PATCH, PUT, DELETE, POST
        return request.user.is_staff
    
class IsOwnerOrAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        # Everyone can view
        if request.method in SAFE_METHODS:
            return True
        # Login required for Create
        return request.user.is_authenticated
    def has_object_permission(self, request, view, obj):
        # Everyone can view
        if request.method in SAFE_METHODS:
            return True

        # Admin can edit/delete any todo
        if request.user.role == "ADMIN":
            return True
        # Owner can edit/delete own todo
        return obj.created_by == request.user