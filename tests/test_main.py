import platform
import unittest

from main import check_system


class CheckSystemTests(unittest.TestCase):
    def test_reports_ok(self):
        self.assertEqual(check_system()["status"], "ok")

    def test_reports_running_python_version(self):
        self.assertEqual(check_system()["python_version"], platform.python_version())
