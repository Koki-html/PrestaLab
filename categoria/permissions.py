from rest_framework.permissions import BasePermission, SAFE_METHODS

class LecturaOAdmin(BasePermission):
    """
    Permiso personalizado que permite el acceso de lectura a todos los usuarios,
    pero restringe el acceso de escritura solo a los usuarios administradores.
    """
    def has_permission(self, request, view):
        return (
            bool(request.user and request.user.is_authenticated)
            and (request.method in SAFE_METHODS or request.user.is_staff)
        )