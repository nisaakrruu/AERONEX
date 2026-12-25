
import unittest

from aeronex.system_info import (
    collect_system_info,
    format_system_report
)


class TestSystemInfo(unittest.TestCase):

    def setUp(self):
        self.info = collect_system_info()

    def test_project_name(self):
        self.assertEqual(self.info.app_name, "AERONEX")

    def test_project_version(self):
        self.assertEqual(self.info.version, "0.1.0")

    def test_python_version_exists(self):
        self.assertTrue(self.info.python_version)

    def test_operating_system_exists(self):
        self.assertTrue(self.info.operating_system)

    def test_report_contains_status(self):
        report = format_system_report(self.info)

        self.assertIn("System Status : READY", report)


if __name__ == "__main__":
    unittest.main()
