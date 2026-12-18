from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from functools import wraps

def is_caregiver(user):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name="Caregiver").exists()
    )

def caregiver_required(view_func):
    @login_required
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not is_caregiver(request.user):
            raise PermissionDenied("Only Caregivers can perform this action.")

        return view_func(request, *args, **kwargs)

    return _wrapped_view