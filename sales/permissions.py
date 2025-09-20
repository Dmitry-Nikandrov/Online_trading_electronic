from rest_framework import permissions


class IsActiveUser(permissions.BasePermission):
    """
    Проверка активного статуса пользователя и его аутентификации.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_active
