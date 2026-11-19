import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.hr_agent import parse_leave_application

class TestAgents(unittest.TestCase):
    def test_parse_leave_application_single_turn(self):
        messages = [
            {"role": "user", "content": "I want to apply for 3 days of sick leave for employee id 102"}
        ]
        parsed = parse_leave_application(messages)
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["emp_id"], 102)
        self.assertEqual(parsed["days"], 3)
        self.assertEqual(parsed["reason"], "Sick leave")

    def test_parse_leave_application_multi_turn(self):
        messages = [
            {"role": "user", "content": "I need to take leave"},
            {"role": "assistant", "content": "Please provide your employee id and days of leave"},
            {"role": "user", "content": "Employee id 5, 2 days for vacation"}
        ]
        parsed = parse_leave_application(messages)
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["emp_id"], 5)
        self.assertEqual(parsed["days"], 2)
        self.assertEqual(parsed["reason"], "Vacation")

    def test_parse_leave_application_report_query_not_leave(self):
        messages = [
            {"role": "user", "content": "Please generate a PDF report for employee id 1 leave history"}
        ]
        parsed = parse_leave_application(messages)
        self.assertIsNone(parsed)

    def test_parse_leave_application_balance_query_not_leave(self):
        messages = [
            {"role": "user", "content": "What is the leave balance for employee 2?"}
        ]
        parsed = parse_leave_application(messages)
        self.assertIsNone(parsed)

    def test_parse_leave_application_after_finalized_leave(self):
        messages = [
            {"role": "user", "content": "Apply for 1 day leave for employee 1 reason fever"},
            {"role": "assistant", "content": "Your leave request has been approved successfully!"},
            {"role": "user", "content": "Now give me the download report for this"}
        ]
        parsed = parse_leave_application(messages)
        self.assertIsNone(parsed)

if __name__ == "__main__":
    unittest.main()
