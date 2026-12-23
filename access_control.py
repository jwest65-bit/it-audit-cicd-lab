
PERMISSIONS = {
    "admin": {"read", "write", "delete"},
    "employee": {"read", "write", "delete"},
    "auditor": {"read"}
}

def has_access(role, permission, active=True):
    if not active:
        return False

    return permission in PERMISSIONS.get(role, set())
