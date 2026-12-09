import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import HTTPException
from langchain_core.messages import HumanMessage
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import auth
import main
import models
from agents import hr_agent, sales_agent
from database import Base


class TestApprovalsRBACAndLeaveFlow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = create_engine(
            "sqlite:///./test_approvals_rbac.db",
            connect_args={"check_same_thread": False},
        )
        cls.TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=cls.engine)
        cls.orig_hr_session_local = hr_agent.SessionLocal
        cls.orig_sales_session_local = sales_agent.SessionLocal
        hr_agent.SessionLocal = cls.TestingSessionLocal
        sales_agent.SessionLocal = cls.TestingSessionLocal
        Base.metadata.drop_all(bind=cls.engine)
        Base.metadata.create_all(bind=cls.engine)

    @classmethod
    def tearDownClass(cls):
        hr_agent.SessionLocal = cls.orig_hr_session_local
        sales_agent.SessionLocal = cls.orig_sales_session_local
        cls.engine.dispose()
        if os.path.exists("test_approvals_rbac.db"):
            os.remove("test_approvals_rbac.db")

    def setUp(self):
        Base.metadata.drop_all(bind=self.engine)
        Base.metadata.create_all(bind=self.engine)
        db = self.TestingSessionLocal()
        try:
            self.admin = models.User(
                name="Admin User",
                email="admin@test.com",
                hashed_password=auth.hash_password("pass"),
                role="admin",
                department="Executive",
            )
            self.hr = models.User(
                name="HR Manager",
                email="hr@test.com",
                hashed_password=auth.hash_password("pass"),
                role="hr",
                department="HR",
            )
            self.sales = models.User(
                name="Sales Director",
                email="sales@test.com",
                hashed_password=auth.hash_password("pass"),
                role="sales",
                department="Sales",
            )
            self.employee_user = models.User(
                name="Regular Employee",
                email="emp@test.com",
                hashed_password=auth.hash_password("pass"),
                role="employee",
                department="Engineering",
            )
            self.emp_record = models.Employee(
                id=1,
                name="Regular Employee",
                email="emp@test.com",
                department="Engineering",
                leave_balance=15,
                is_active=True,
            )
            db.add_all([self.admin, self.hr, self.sales, self.employee_user, self.emp_record])
            db.commit()
            for u in (self.admin, self.hr, self.sales, self.employee_user):
                db.refresh(u)
        finally:
            db.close()

    def test_approval_routes_require_authenticated_user_dependency(self):
        for route in main.app.routes:
            if getattr(route, "path", None) in ("/api/approvals", "/api/approvals/{approval_id}/action", "/api/approve"):
                dep_calls = [d.call for d in route.dependant.dependencies]
                self.assertIn(auth.get_current_user, dep_calls)

    def test_short_leave_requires_manager_approval_and_blocks_employee_approval(self):
        result = hr_agent.apply_leave_request.invoke({
            "employee_id": 1,
            "days": 2,
            "reason": "Personal time",
        })
        self.assertIn("has been submitted and recorded", result)
        self.assertIn("Manager authorization is required", result)

        db = self.TestingSessionLocal()
        try:
            emp = db.query(models.Employee).filter(models.Employee.id == 1).first()
            leave_req = db.query(models.LeaveRequest).first()
            approval = db.query(models.ApprovalRequest).first()
            self.assertEqual(emp.leave_balance, 15)
            self.assertEqual(leave_req.status, "Pending Approval")
            self.assertEqual(approval.status, "Pending")
            self.assertEqual(approval.category, "HR")
            approval_id = approval.id

            # Employee must be blocked (403) from viewing or approving
            with self.assertRaises(HTTPException) as ctx_list:
                main.get_approvals(db=db, current_user=self.employee_user)
            self.assertEqual(ctx_list.exception.status_code, 403)

            with self.assertRaises(HTTPException) as ctx_emp:
                main.take_approval_action(
                    approval_id=approval_id,
                    request=main.ActionRequest(action="approve"),
                    db=db,
                    current_user=self.employee_user,
                )
            self.assertEqual(ctx_emp.exception.status_code, 403)

            # Sales manager must be blocked (403) from approving HR leave
            with self.assertRaises(HTTPException) as ctx_sales:
                main.take_approval_action(
                    approval_id=approval_id,
                    request=main.ActionRequest(action="approve"),
                    db=db,
                    current_user=self.sales,
                )
            self.assertEqual(ctx_sales.exception.status_code, 403)

            # HR manager approves -> Approval + LeaveRequest updated and balance deducted
            res = main.take_approval_action(
                approval_id=approval_id,
                request=main.ActionRequest(action="approve"),
                db=db,
                current_user=self.hr,
            )
            self.assertEqual(res["status"], "success")

            db.refresh(emp)
            db.refresh(leave_req)
            db.refresh(approval)
            self.assertEqual(emp.leave_balance, 13)
            self.assertEqual(leave_req.status, "Approved")
            self.assertEqual(approval.status, "Approved")
            self.assertEqual(approval.reviewer_name, "HR Manager")

            # Double-approval must fail with 400 and not double-deduct
            with self.assertRaises(HTTPException) as ctx_double:
                main.take_approval_action(
                    approval_id=approval_id,
                    request=main.ActionRequest(action="approve"),
                    db=db,
                    current_user=self.admin,
                )
            self.assertEqual(ctx_double.exception.status_code, 400)
            db.refresh(emp)
            self.assertEqual(emp.leave_balance, 13)
        finally:
            db.close()

    def test_hr_manager_reject_updates_leave_without_deducting_balance(self):
        hr_agent.apply_leave_request.invoke({
            "employee_id": 1,
            "days": 3,
            "reason": "Vacation",
        })
        db = self.TestingSessionLocal()
        try:
            approval = db.query(models.ApprovalRequest).first()
            res = main.take_approval_action(
                approval_id=approval.id,
                request=main.ActionRequest(action="reject"),
                db=db,
                current_user=self.hr,
            )
            self.assertEqual(res["status"], "success")

            emp = db.query(models.Employee).filter(models.Employee.id == 1).first()
            leave_req = db.query(models.LeaveRequest).first()
            db.refresh(approval)
            self.assertEqual(emp.leave_balance, 15)
            self.assertEqual(leave_req.status, "Rejected")
            self.assertEqual(approval.status, "Rejected")
        finally:
            db.close()


    def test_only_employee_role_can_apply_leave_via_hr_agent(self):
        for non_employee_role in ("hr", "admin"):
            res = hr_agent.process_hr_query({
                "messages": [HumanMessage(content="Apply leave for 2 days for employee 1 reason vacation")],
                "user_role": non_employee_role,
                "user_id": 2,
                "user_name": "Manager",
                "require_approval": False,
                "approval_granted": False,
                "pending_action": {},
            })
            reply = res["messages"][-1].content
            self.assertIn("Action Restricted by Role Separation", reply)

        db = self.TestingSessionLocal()
        try:
            self.assertEqual(db.query(models.LeaveRequest).count(), 0)
            self.assertEqual(db.query(models.ApprovalRequest).count(), 0)
        finally:
            db.close()

        emp_res = hr_agent.process_hr_query({
            "messages": [HumanMessage(content="Apply leave for 2 days for employee 1 reason vacation")],
            "user_role": "employee",
            "user_id": 5,
            "user_name": "Regular Employee",
            "require_approval": False,
            "approval_granted": False,
            "pending_action": {},
        })
        self.assertIn("Manager authorization is required", emp_res["messages"][-1].content)

        db = self.TestingSessionLocal()
        try:
            self.assertEqual(db.query(models.LeaveRequest).count(), 1)
            self.assertEqual(db.query(models.ApprovalRequest).count(), 1)
        finally:
            db.close()

    def test_sales_creates_deal_and_only_admin_can_approve_it(self):
        db = self.TestingSessionLocal()
        try:
            db.add(models.Product(id=1, name="Enterprise AI Suite", description="Suite", price=1200.0))
            db.commit()
        finally:
            db.close()

        # Admin cannot place sales orders via Sales Agent
        admin_order_res = sales_agent.process_sales_query({
            "messages": [HumanMessage(content="I want to place a new sales order for customer 1001")],
            "user_role": "admin",
            "user_id": 1,
            "user_name": "Admin User",
            "require_approval": False,
            "approval_granted": False,
            "pending_action": {},
        })
        self.assertIn("Action Restricted by Role Separation", admin_order_res["messages"][-1].content)

        # Sales creates a > $1,000 order -> Pending Approval + ApprovalRequest
        res_msg = sales_agent.create_sales_order.invoke({
            "customer_id": 1001,
            "product_id": 1,
            "quantity": 2,
        })
        self.assertIn("Executive / System Admin", res_msg)

        db = self.TestingSessionLocal()
        try:
            order = db.query(models.Order).first()
            approval = db.query(models.ApprovalRequest).first()
            self.assertEqual(order.status, "Pending Approval")
            self.assertEqual(approval.status, "Pending")
            self.assertEqual(approval.category, "Sales")

            # Sales cannot view or approve deals
            with self.assertRaises(HTTPException) as ctx_list:
                main.get_approvals(db=db, current_user=self.sales)
            self.assertEqual(ctx_list.exception.status_code, 403)

            with self.assertRaises(HTTPException) as ctx_act:
                main.take_approval_action(
                    approval_id=approval.id,
                    request=main.ActionRequest(action="approve"),
                    db=db,
                    current_user=self.sales,
                )
            self.assertEqual(ctx_act.exception.status_code, 403)

            # Admin approves the deal -> Order becomes Completed
            ok_res = main.take_approval_action(
                approval_id=approval.id,
                request=main.ActionRequest(action="approve"),
                db=db,
                current_user=self.admin,
            )
            self.assertEqual(ok_res["status"], "success")
            db.refresh(order)
            db.refresh(approval)
            self.assertEqual(order.status, "Completed")
            self.assertEqual(approval.status, "Approved")
        finally:
            db.close()

    def test_reports_and_documents_are_separated_by_department_role(self):
        sales_reports = main.list_reports(current_user=self.sales)
        for rep in sales_reports:
            self.assertEqual(rep["domain"], "sales")

        hr_reports = main.list_reports(current_user=self.hr)
        for rep in hr_reports:
            self.assertEqual(rep["domain"], "hr")

        with self.assertRaises(HTTPException) as ctx_emp:
            main.list_reports(current_user=self.employee_user)
        self.assertEqual(ctx_emp.exception.status_code, 403)

        db = self.TestingSessionLocal()
        try:
            with self.assertRaises(HTTPException) as ctx_sales_hr_gen:
                main.generate_report(
                    request=main.GenerateReportRequest(report_type="hr", file_format="pdf"),
                    db=db,
                    current_user=self.sales,
                )
            self.assertEqual(ctx_sales_hr_gen.exception.status_code, 403)

            with self.assertRaises(HTTPException) as ctx_hr_sales_gen:
                main.generate_report(
                    request=main.GenerateReportRequest(report_type="sales", file_format="pdf"),
                    db=db,
                    current_user=self.hr,
                )
            self.assertEqual(ctx_hr_sales_gen.exception.status_code, 403)

            db.add_all([
                models.KnowledgeDocument(filename="hr.md", title="HR Policy", category="HR"),
                models.KnowledgeDocument(filename="sales.md", title="Sales Playbook", category="Sales"),
            ])
            db.commit()

            sales_docs = main.list_documents(db=db, current_user=self.sales)
            self.assertEqual([d["category"] for d in sales_docs], ["Sales"])

            hr_docs = main.list_documents(db=db, current_user=self.hr)
            self.assertEqual([d["category"] for d in hr_docs], ["HR"])
        finally:
            db.close()


if __name__ == "__main__":
    unittest.main()
