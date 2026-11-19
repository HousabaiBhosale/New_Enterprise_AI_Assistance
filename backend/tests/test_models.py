import unittest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base
import models

class TestModels(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine("sqlite:///:memory:", echo=False)
        Base.metadata.create_all(bind=self.engine)
        self.Session = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self.db = self.Session()

    def tearDown(self):
        self.db.close()
        Base.metadata.drop_all(bind=self.engine)

    def test_user_creation(self):
        user = models.User(name="Jane Doe", email="jane@enterprise.com", hashed_password="hashed_pass_value", role="sales")
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        self.assertIsNotNone(user.id)
        self.assertEqual(user.email, "jane@enterprise.com")

    def test_audit_log_creation(self):
        log = models.AuditLog(user_id=1, user_name="Admin", action="LOGIN", resource="AUTH")
        self.db.add(log)
        self.db.commit()
        self.db.refresh(log)
        self.assertIsNotNone(log.id)
        self.assertEqual(log.status, "SUCCESS")

    def test_approval_request_creation(self):
        approval = models.ApprovalRequest(
            title="Big Deal Order #999",
            category="Sales",
            requested_by_agent="Sales Agent",
            impact="$50,000"
        )
        self.db.add(approval)
        self.db.commit()
        self.db.refresh(approval)
        self.assertIsNotNone(approval.id)
        self.assertEqual(approval.status, "Pending")

    def test_employee_and_leave_creation(self):
        emp = models.Employee(name="Jane Doe", email="jane@enterprise.com", department="Sales", leave_balance=18)
        self.db.add(emp)
        self.db.commit()
        self.db.refresh(emp)
        self.assertIsNotNone(emp.id)

        leave = models.LeaveRequest(employee_id=emp.id, reason="Vacation", status="Approved")
        self.db.add(leave)
        self.db.commit()
        self.db.refresh(leave)
        self.assertIsNotNone(leave.id)
        self.assertEqual(leave.status, "Approved")

    def test_order_and_support_ticket(self):
        prod = models.Product(name="Enterprise Cloud License", description="Cloud suite", price=1200.0)
        self.db.add(prod)
        self.db.commit()
        self.db.refresh(prod)

        order = models.Order(customer_id=101, product_id=prod.id, quantity=10, total_price=12000.0, status="Completed")
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        self.assertIsNotNone(order.id)
        self.assertEqual(order.total_price, 12000.0)

        ticket = models.SupportTicket(customer_id=101, subject="API Integration Question", priority="Medium", status="Open")
        self.db.add(ticket)
        self.db.commit()
        self.db.refresh(ticket)
        self.assertIsNotNone(ticket.id)
        self.assertEqual(ticket.priority, "Medium")

if __name__ == "__main__":
    unittest.main()
