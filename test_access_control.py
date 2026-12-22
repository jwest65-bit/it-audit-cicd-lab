
import unittest
from access_control import has_access

class TestAccessControl(unittest.TestCase):

    def test_admin_can_delete(self):
        self.assertTrue(has_access("admin", "delete"))

    def test_employee_cannot_delete(self):
        self.assertFalse(has_access("employee", "delete"))

    def test_auditor_can_read(self):
        self.assertTrue(has_access("auditor", "read"))

    def test_auditor_cannot_write(self):
        self.assertFalse(has_access("auditor", "write"))

    def test_inactive_user_denied(self):
        self.assertFalse(has_access("admin", "read", False))

    def test_unknown_role_denied(self):
        self.assertFalse(has_access("unknown", "read"))

if __name__ == "__main__":
    unittest.main()
