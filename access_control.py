
PERMISSIONS = {
    "admin": {"read", "write", "delete"},
    # Employees cannot delete records (least privilege).
    "employee": {"read", "write"},
    "auditor": {"read"}
}

def has_access(role, permission, active=True):
    if not active:
        return False

    return permission in PERMISSIONS.get(role, set())
