from functools import wraps


def admin_required(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        current_user = getattr(self, "current_user", None)
        if not getattr(current_user, "is_admin", False):
            raise PermissionError("Доступ запрещен: требуются права администратора")
        return func(self, *args, **kwargs)

    return wrapper
