from rest_framework.permissions import BasePermission, SAFE_METHODS


class LecturaOAdmin(BasePermission):
    """
    Permite las solicitudes de lectura y restringe las de escritura a administradores.
    """

    def has_permission(self, request, view):
        return (
            bool(request.user and request.user.is_authenticated)
            and (request.method in SAFE_METHODS or request.user.is_staff)
        )
