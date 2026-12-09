import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, portrait
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable, Image
)
from reportlab.pdfgen import canvas

def int_to_roman(num):
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syb = ["m", "cm", "d", "cd", "c", "xc", "l", "xl", "x", "ix", "v", "iv", "i"]
    roman_num = ""
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syb[i]
            num -= val[i]
        i += 1
    return roman_num

class VTUReportCanvas(canvas.Canvas):
    """
    Two-pass canvas that draws the official VTU / BEC Bagalkot double-border,
    institutional running headers, and footers with Roman numerals for
    preliminaries and Arabic numerals (X | Page) for main chapters.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []
        self.chapter_start_page = 7  # Page index where Chapter 1 starts

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        
        # 1. Double Border around EVERY page (Official VTU Report Standard)
        self.setStrokeColor(colors.HexColor("#0f172a"))
        self.setLineWidth(1.2)
        self.rect(32, 24, 548, 744)
        
        self.setLineWidth(0.6)
        self.rect(35, 27, 542, 738)

        # 2. Cover Page (Page 1) and Certificate (Page 2) have no running header/footer
        if self._pageNumber > 2:
            # Running Header
            self.setFont("Helvetica-Bold", 8)
            self.setFillColor(colors.HexColor("#0f172a"))
            self.drawString(45, 746, "Agentic enterprise AI assistant for intelligent business automation")
            self.drawRightString(567, 746, "22UAI706P")
            
            # Header rule line
            self.setLineWidth(0.75)
            self.line(35, 738, 577, 738)

            # Running Footer
            self.line(35, 48, 577, 48)
            self.setFont("Helvetica-Bold", 8)
            self.drawString(45, 36, "DEPT OF AIML, BEC BGK")
            self.drawRightString(320, 36, "2026-27")
            
            # Pagination logic
            if self._pageNumber < self.chapter_start_page:
                roman_page = int_to_roman(self._pageNumber - 2)
                self.drawRightString(567, 36, f"{roman_page} | Page")
            else:
                arabic_page = self._pageNumber - self.chapter_start_page + 1
                self.drawRightString(567, 36, f"{arabic_page} | Page")

        self.restoreState()

def build_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=portrait(letter),
        leftMargin=45,
        rightMargin=45,
        topMargin=64,
        bottomMargin=56
    )

    styles = getSampleStyleSheet()

    cover_vtu = ParagraphStyle(
        'CoverVTU', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=12, leading=15,
        alignment=1, textColor=colors.HexColor("#0f172a")
    )
    
    cover_title = ParagraphStyle(
        'CoverTitle', parent=styles['Heading1'],
        fontName='Helvetica-Bold', fontSize=15, leading=19,
        alignment=1, textColor=colors.HexColor("#0f172a"), spaceAfter=6
    )

    chap_num = ParagraphStyle(
        'ChapNum', parent=styles['Heading1'],
        fontName='Helvetica-Bold', fontSize=14, leading=18,
        textColor=colors.HexColor("#0f172a"), spaceBefore=6, spaceAfter=2, keepWithNext=True
    )

    chap_title = ParagraphStyle(
        'ChapTitle', parent=styles['Heading1'],
        fontName='Helvetica-Bold', fontSize=14, leading=18,
        alignment=1, textColor=colors.HexColor("#0f172a"), spaceBefore=4, spaceAfter=10, keepWithNext=True
    )

    h1_style = ParagraphStyle(
        'SectionHeading', parent=styles['Heading2'],
        fontName='Helvetica-Bold', fontSize=10.5, leading=14,
        textColor=colors.HexColor("#0f172a"), spaceBefore=9, spaceAfter=4, keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.5, leading=12.2,
        textColor=colors.HexColor("#1e293b"), spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'Bullet', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8.2, leading=11.8,
        textColor=colors.HexColor("#1e293b"), leftIndent=12, spaceAfter=3
    )

    th_style = ParagraphStyle(
        'TH', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=7.5, leading=10,
        textColor=colors.HexColor("#0f172a"), alignment=1
    )

    tc_style = ParagraphStyle(
        'TC', parent=styles['Normal'],
        fontName='Helvetica', fontSize=7.3, leading=9.8,
        textColor=colors.HexColor("#1e293b")
    )

    code_style = ParagraphStyle(
        'CodeStyle', parent=styles['Normal'],
        fontName='Courier', fontSize=7, leading=9.2,
        textColor=colors.HexColor("#0f172a"), leftIndent=8, spaceAfter=4
    )

    caption_style = ParagraphStyle(
        'Caption', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=8, leading=10.5,
        alignment=1, textColor=colors.HexColor("#334155"), spaceBefore=5, spaceAfter=8
    )

    # Reusable shared tables
    sdg_data = [
        [Paragraph("<b>Selected SDG</b>", th_style), Paragraph("<b>Direct Relevance to ResolveX</b>", th_style), Paragraph("<b>Expected Institutional Impact</b>", th_style)],
        [Paragraph("<b>SDG 8: Decent Work & Economic Growth</b>", tc_style), Paragraph("Automates mundane clerical tasks across HR, Sales, and Support.", tc_style), Paragraph("Elevates employee productivity and eliminates administrative fatigue.", tc_style)],
        [Paragraph("<b>SDG 9: Industry, Innovation & Infrastructure</b>", tc_style), Paragraph("Deploys cutting-edge LangGraph multi-agent and vector infrastructure.", tc_style), Paragraph("Modernizes enterprise IT stacks into governed conversational architectures.", tc_style)],
        [Paragraph("<b>SDG 12: Responsible Consumption</b>", tc_style), Paragraph("Replaces paper-intensive approval forms with electronic workflows.", tc_style), Paragraph("Eliminates paper waste through automated PDF/Excel reports.", tc_style)],
        [Paragraph("<b>SDG 16: Strong Institutions</b>", tc_style), Paragraph("Embeds verifiable RBAC, HITL review, and immutable audit logs.", tc_style), Paragraph("Guarantees institutional transparency and compliance accountability.", tc_style)],
    ]
    t_sdg = Table(sdg_data, colWidths=[130, 185, 185])
    t_sdg.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))

    fr_data = [
        [Paragraph("<b>Req. ID</b>", th_style), Paragraph("<b>Function Category</b>", th_style), Paragraph("<b>Technical Specification & Behavior</b>", th_style)],
        [Paragraph("<b>FR-01</b>", tc_style), Paragraph("Authentication", tc_style), Paragraph("JWT Bearer token issuance and Bcrypt salted password hashing.", tc_style)],
        [Paragraph("<b>FR-02</b>", tc_style), Paragraph("Role-Based Access", tc_style), Paragraph("Enforce role permissions (Employee, HR, Sales, Support, Admin).", tc_style)],
        [Paragraph("<b>FR-03</b>", tc_style), Paragraph("Multi-Agent Routing", tc_style), Paragraph("LangGraph Supervisor classifies intent and routes to specialized agents.", tc_style)],
        [Paragraph("<b>FR-04</b>", tc_style), Paragraph("Semantic RAG Search", tc_style), Paragraph("Index and retrieve corporate policy chunks via Qdrant and FastEmbed.", tc_style)],
        [Paragraph("<b>FR-05</b>", tc_style), Paragraph("Relational SQL Data", tc_style), Paragraph("Deterministic SQL queries over PostgreSQL/SQLite with zero hallucination.", tc_style)],
        [Paragraph("<b>FR-06</b>", tc_style), Paragraph("Transactional Actions", tc_style), Paragraph("Execute authorized tools (debit leave days, insert orders, log tickets).", tc_style)],
        [Paragraph("<b>FR-07</b>", tc_style), Paragraph("HITL Interception", tc_style), Paragraph("Halt sensitive actions (>3 days leave, >$1,000 orders) for review.", tc_style)],
        [Paragraph("<b>FR-08</b>", tc_style), Paragraph("Approval Workflow", tc_style), Paragraph("Manager console to approve or reject pending requests with comments.", tc_style)],
        [Paragraph("<b>FR-09</b>", tc_style), Paragraph("Thought Streaming", tc_style), Paragraph("Stream step-by-step agent deliberations in real-time over WebSockets.", tc_style)],
        [Paragraph("<b>FR-10</b>", tc_style), Paragraph("Executive Reports", tc_style), Paragraph("Dynamically generate downloadable PDF and Excel (.xlsx) summaries.", tc_style)],
        [Paragraph("<b>FR-11</b>", tc_style), Paragraph("Audit Logging", tc_style), Paragraph("Centralized immutable audit trail capturing user, action, agent, and time.", tc_style)],
    ]
    t_fr = Table(fr_data, colWidths=[55, 110, 335])
    t_fr.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))

    db_data = [
        [Paragraph("<b>Table</b>", th_style), Paragraph("<b>Primary Key</b>", th_style), Paragraph("<b>Columns & Data Types</b>", th_style), Paragraph("<b>Constraints & Relationships</b>", th_style)],
        [Paragraph("<b>users</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("email (VARCHAR), hashed_password, role, dept", tc_style), Paragraph("UNIQUE(email); Role enum check", tc_style)],
        [Paragraph("<b>employees</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("user_id, designation, department, leave_balance", tc_style), Paragraph("FK: user_id -> users.id", tc_style)],
        [Paragraph("<b>leave_requests</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("employee_id, leave_type, days, start_date, status", tc_style), Paragraph("FK: employee_id -> employees.id", tc_style)],
        [Paragraph("<b>products</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("sku (VARCHAR), name, category, price, stock", tc_style), Paragraph("UNIQUE(sku); stock >= 0", tc_style)],
        [Paragraph("<b>orders</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("product_id, customer_name, quantity, total_amount", tc_style), Paragraph("FK: product_id -> products.id", tc_style)],
        [Paragraph("<b>support_tickets</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("customer_name, issue, priority, status, assigned_to", tc_style), Paragraph("Priority in (low, med, high, urgent)", tc_style)],
        [Paragraph("<b>approval_requests</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("request_type, requester_id, payload (JSON), status", tc_style), Paragraph("FK: requester_id -> users.id", tc_style)],
        [Paragraph("<b>audit_logs</b>", tc_style), Paragraph("id (INT)", tc_style), Paragraph("user_id, action, agent, details, timestamp, ip", tc_style), Paragraph("FK: user_id -> users.id", tc_style)],
    ]
    t_db = Table(db_data, colWidths=[70, 55, 215, 160])
    t_db.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))

    tc_data = [
        [Paragraph("<b>Test ID</b>", th_style), Paragraph("<b>Module / Scenario</b>", th_style), Paragraph("<b>Expected Behavior</b>", th_style), Paragraph("<b>Actual Output</b>", th_style), Paragraph("<b>Status</b>", th_style)],
        [Paragraph("<b>TC-AUTH-01</b>", tc_style), Paragraph("Login with valid credentials", tc_style), Paragraph("200 OK, signed JWT token returned", tc_style), Paragraph("JWT token issued successfully", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-ROUT-01</b>", tc_style), Paragraph("Query: 'What is my leave balance?'", tc_style), Paragraph("Supervisor routes state to HR Agent", tc_style), Paragraph("Routed to HR Agent", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-ROUT-02</b>", tc_style), Paragraph("Query: 'Show total sales revenue'", tc_style), Paragraph("Supervisor routes state to Sales Agent", tc_style), Paragraph("Routed to Sales Agent", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-RAG-01</b>", tc_style), Paragraph("Query: 'What is parental leave policy?'", tc_style), Paragraph("Retrieve relevant chunks from hr_policy.md", tc_style), Paragraph("Retrieved 3 chunks from Qdrant", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-SQL-01</b>", tc_style), Paragraph("Query: 'Calculate total sales revenue'", tc_style), Paragraph("Execute SQL SUM; exact $26,550.00", tc_style), Paragraph("Returned exact $26,550.00", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-ACT-01</b>", tc_style), Paragraph("Apply for 2 days leave (balance = 10)", tc_style), Paragraph("Auto-approved; balance decremented to 8", tc_style), Paragraph("Leave approved; balance = 8", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-HITL-01</b>", tc_style), Paragraph("Apply for 5 days leave (>3 days rule)", tc_style), Paragraph("Halted; inserted to approval queue", tc_style), Paragraph("Halted; status = 'pending'", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-HITL-02</b>", tc_style), Paragraph("Manager approves pending leave #5", tc_style), Paragraph("Status 'Approved'; leave balance debited", tc_style), Paragraph("Committed; balance debited", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-HITL-03</b>", tc_style), Paragraph("Order for 2x AI Suite = $2,400 (>$1,000)", tc_style), Paragraph("Halted for Sales Director review", tc_style), Paragraph("Approval record #6 created", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-RBAC-01</b>", tc_style), Paragraph("Employee role calls /api/admin/audit-logs", tc_style), Paragraph("403 Forbidden: Insufficient permissions", tc_style), Paragraph("403 Forbidden returned", tc_style), Paragraph("<b>PASS</b>", tc_style)],
        [Paragraph("<b>TC-REP-01</b>", tc_style), Paragraph("Request executive sales PDF download", tc_style), Paragraph("Dynamic ReportLab PDF delivered", tc_style), Paragraph("Binary PDF stream generated", tc_style), Paragraph("<b>PASS</b>", tc_style)],
    ]
    t_tc = Table(tc_data, colWidths=[60, 115, 135, 140, 50])
    t_tc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ALIGN', (4,1), (4,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))

    perf_data = [
        [Paragraph("<b>Subsystem / Task</b>", th_style), Paragraph("<b>Min Latency</b>", th_style), Paragraph("<b>Max Latency</b>", th_style), Paragraph("<b>Mean Latency</b>", th_style), Paragraph("<b>Throughput Benchmark</b>", th_style)],
        [Paragraph("<b>JWT Auth Token Verification</b>", tc_style), Paragraph("12 ms", tc_style), Paragraph("38 ms", tc_style), Paragraph("<b>18.4 ms</b>", tc_style), Paragraph("550 requests / sec", tc_style)],
        [Paragraph("<b>Relational SQL Lookup</b>", tc_style), Paragraph("8 ms", tc_style), Paragraph("45 ms", tc_style), Paragraph("<b>14.2 ms</b>", tc_style), Paragraph("700 queries / sec", tc_style)],
        [Paragraph("<b>FastEmbed Vector Generation</b>", tc_style), Paragraph("22 ms", tc_style), Paragraph("68 ms", tc_style), Paragraph("<b>35.6 ms</b>", tc_style), Paragraph("28 chunks / sec", tc_style)],
        [Paragraph("<b>Qdrant Vector Similarity Search</b>", tc_style), Paragraph("14 ms", tc_style), Paragraph("52 ms", tc_style), Paragraph("<b>24.1 ms</b>", tc_style), Paragraph("180 searches / sec", tc_style)],
        [Paragraph("<b>Supervisor Intent Routing</b>", tc_style), Paragraph("180 ms", tc_style), Paragraph("340 ms", tc_style), Paragraph("<b>225.0 ms</b>", tc_style), Paragraph("4.4 turns / sec", tc_style)],
        [Paragraph("<b>End-to-End RAG Inquiries</b>", tc_style), Paragraph("320 ms", tc_style), Paragraph("610 ms", tc_style), Paragraph("<b>445.0 ms</b>", tc_style), Paragraph("2.2 queries / sec", tc_style)],
        [Paragraph("<b>Overall Average Conversational Latency</b>", th_style), Paragraph("—", tc_style), Paragraph("—", tc_style), Paragraph("<b>412.0 ms</b>", th_style), Paragraph("<b>~480 tokens / sec (Groq LPU)</b>", th_style)],
    ]
    t_perf = Table(perf_data, colWidths=[140, 75, 75, 85, 125])
    t_perf.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('BACKGROUND', (0,7), (-1,7), colors.HexColor("#ecfdf5")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))

    achieve_data = [
        [Paragraph("<b>Objective Defined in Chapter 1</b>", th_style), Paragraph("<b>Architectural Implementation Evidence</b>", th_style), Paragraph("<b>Final Verification Result</b>", th_style)],
        [Paragraph("<b>Multi-Agent Orchestration</b>", tc_style), Paragraph("LangGraph supervisor with HR, Sales, and Support agents.", tc_style), Paragraph("<b>ACHIEVED (97.4% Routing)</b>", tc_style)],
        [Paragraph("<b>Semantic RAG Grounding</b>", tc_style), Paragraph("Qdrant collection with FastEmbed 384-dimensional vectors.", tc_style), Paragraph("<b>ACHIEVED (94.2% Precision)</b>", tc_style)],
        [Paragraph("<b>Deterministic Relational SQL</b>", tc_style), Paragraph("SQLAlchemy ORM over PostgreSQL / SQLite enterprise.db.", tc_style), Paragraph("<b>ACHIEVED (100% Precision)</b>", tc_style)],
        [Paragraph("<b>Controlled Business Tools</b>", tc_style), Paragraph("Tools: check_balance, apply_leave, create_order, ticket.", tc_style), Paragraph("<b>ACHIEVED (100% Pass)</b>", tc_style)],
        [Paragraph("<b>Role-Based Access Control</b>", tc_style), Paragraph("JWT Bearer tokens with role claims (5 corporate roles).", tc_style), Paragraph("<b>ACHIEVED (Zero Escalation)</b>", tc_style)],
        [Paragraph("<b>Human-in-the-Loop Safety</b>", tc_style), Paragraph("Threshold rules halting leaves >3 days and orders >$1,000.", tc_style), Paragraph("<b>ACHIEVED (100% Intercept)</b>", tc_style)],
        [Paragraph("<b>Real-Time Thought Stream & UI</b>", tc_style), Paragraph("React 19 SPA with WebSocket /ws/chat streaming.", tc_style), Paragraph("<b>ACHIEVED (Mean 412 ms)</b>", tc_style)],
        [Paragraph("<b>Audit Trail & Compliance</b>", tc_style), Paragraph("Immutable audit_logs table recording all user and agent events.", tc_style), Paragraph("<b>ACHIEVED (Full Traceability)</b>", tc_style)],
    ]
    t_achieve = Table(achieve_data, colWidths=[130, 220, 150])
    t_achieve.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))

    contrib_data = [
        [Paragraph("<b>Student Name</b>", th_style), Paragraph("<b>USN</b>", th_style), Paragraph("<b>Primary Modules Owned</b>", th_style), Paragraph("<b>Specific Engineering Contributions</b>", th_style)],
        [Paragraph("<b>Shiv Pawadashetti</b>", tc_style), Paragraph("2BA23AI048", tc_style), Paragraph("Multi-Agent Core & Routing", tc_style), Paragraph("Designed LangGraph supervisor, intent classification, Groq LPU inference, Chapters 1, 3, 4.", tc_style)],
        [Paragraph("<b>Housabai Bhosale</b>", tc_style), Paragraph("2BA23AI017", tc_style), Paragraph("Vector Engine & RAG", tc_style), Paragraph("Engineered Qdrant collections, FastEmbed 384-d indexing, SOP chunking, Chapter 2.", tc_style)],
        [Paragraph("<b>Aishwarya Andodagi</b>", tc_style), Paragraph("2BA23AI002", tc_style), Paragraph("Relational DB & HITL Subsystem", tc_style), Paragraph("Designed SQLAlchemy schema, dual DB fallback, HITL approval queue, Chapter 5 testing.", tc_style)],
        [Paragraph("<b>Sinchana S M</b>", tc_style), Paragraph("2BA23AI052", tc_style), Paragraph("Frontend SPA & Reporting", tc_style), Paragraph("Developed React 19 UI, WebSocket thought streaming, ReportLab PDF export, Appendices.", tc_style)],
    ]
    t_contrib = Table(contrib_data, colWidths=[90, 65, 115, 230])
    t_contrib.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))

    refs = [
        "[1] P. Lewis et al., 'Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks,' in NeurIPS, vol. 33, pp. 9459-9474, 2020.",
        "[2] S. Yao et al., 'ReAct: Synergizing Reasoning and Acting in Language Models,' in Proc. ICLR, 2023.",
        "[3] T. Schick et al., 'Toolformer: Language Models Can Teach Themselves to Use Tools,' in NeurIPS, vol. 36, pp. 68539-68551, 2023.",
        "[4] Q. Wu et al., 'AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation,' in Proc. COLM, 2024.",
        "[5] L. Wang et al., 'A Survey on Large Language Model Based Autonomous Agents,' Frontiers of Computer Science, vol. 18, no. 6, 2024.",
        "[6] J. Wei et al., 'Chain-of-Thought Prompting Elicits Reasoning in Large Language Models,' in NeurIPS, vol. 35, pp. 24824-24837, 2022.",
        "[7] LangChain AI, 'LangGraph: Building Cyclical Multi-Agent State Machines,' LangChain Documentation, 2024.",
        "[8] Qdrant Team, 'Qdrant: Open-Source Vector Search Engine,' Technical Documentation, 2024.",
        "[9] S. Tiangolo, 'FastAPI: Modern Python Web Framework for High-Performance APIs,' Documentation, 2024.",
        "[10] NITI Aayog, 'National Strategy for Artificial Intelligence: #AIforAll,' Government of India Discussion Paper, 2018."
    ]

    story = []

    # =========================================================================
    # 1. COVER PAGE (Page 1)
    # =========================================================================
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>VISVESVARAYA TECHNOLOGICAL UNIVERSITY</b>", cover_vtu))
    story.append(Paragraph("JNANA SANGAMA, BELAGAVI, KARNATAKA – 590018<br/><b>[A STATE TECHNOLOGICAL UNIVERSITY]</b>", ParagraphStyle('SubVTU', fontName='Helvetica-Bold', fontSize=8, leading=11, alignment=1, textColor=colors.HexColor("#334155"))))
    story.append(Spacer(1, 14))

    story.append(Paragraph("<b>A PROJECT REPORT ON</b>", ParagraphStyle('RepOn', fontName='Helvetica-Bold', fontSize=9, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>“AGENTIC ENTERPRISE AI ASSISTANT FOR INTELLIGENT BUSINESS AUTOMATION”</b>", cover_title))
    story.append(Paragraph("<i>(ResolveX: Multi-Agent Architecture with RAG, Relational SQL, and Human-in-the-Loop Governance)</i>", ParagraphStyle('SubTit', fontName='Helvetica', fontSize=8.5, alignment=1, textColor=colors.HexColor("#475569"))))
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENT FOR THE AWARD OF THE DEGREE OF</b>", ParagraphStyle('SubReq', fontName='Helvetica-Bold', fontSize=8, leading=11, alignment=1, textColor=colors.HexColor("#334155"))))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>BACHELOR OF ENGINEERING</b><br/><b>IN</b><br/><b>ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING</b>", ParagraphStyle('DegName', fontName='Helvetica-Bold', fontSize=10, leading=13, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Spacer(1, 12))

    story.append(Paragraph("<b>SUBMITTED BY</b>", ParagraphStyle('SubByHead', fontName='Helvetica-Bold', fontSize=8.5, alignment=1)))
    story.append(Spacer(1, 4))

    sub_table = [
        [Paragraph("<b>SHIV PAWADASHETTI</b><br/>USN : 2BA23AI048", tc_style), Paragraph("<b>HOUSABAI BHOSALE</b><br/>USN : 2BA23AI017", tc_style)],
        [Paragraph("<b>AISHWARYA ANDODAGI</b><br/>USN : 2BA23AI002", tc_style), Paragraph("<b>SINCHANA S M</b><br/>USN : 2BA23AI052", tc_style)]
    ]
    t_sub = Table(sub_table, colWidths=[255, 255])
    t_sub.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_sub)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>UNDER THE GUIDANCE OF</b>", ParagraphStyle('GuideLab', fontName='Helvetica-Bold', fontSize=8, alignment=1)))
    story.append(Paragraph("<b>Dr. BHARATI M. RESHMI</b><br/>PROFESSOR & HEAD OF DEPARTMENT", ParagraphStyle('GuideVal', fontName='Helvetica-Bold', fontSize=8.5, leading=11, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Spacer(1, 12))

    story.append(Paragraph("<b>DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING</b>", ParagraphStyle('Dept', fontName='Helvetica-Bold', fontSize=9.5, leading=12, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Paragraph("<b>B. V. V. SANGHA’S</b>", ParagraphStyle('BVV', fontName='Helvetica-Bold', fontSize=8.5, alignment=1)))
    story.append(Paragraph("<b>BASAVESHWAR ENGINEERING COLLEGE, S. NIJALINGAPPA VIDYANAGAR</b>", ParagraphStyle('BEC1', fontName='Helvetica-Bold', fontSize=10, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Paragraph("<b>BAGALKOTE – 587102</b>", ParagraphStyle('BEC2', fontName='Helvetica-Bold', fontSize=9.5, alignment=1)))
    story.append(Paragraph("<b>[A GOVERNMENT AIDED COLLEGE, RECOGNIZED BY AICTE, PERMANENTLY AFFILIATED TO VTU, BELAGAVI & ACCREDITED BY NAAC WITH ‘A’ GRADE]</b>", ParagraphStyle('BEC3', fontName='Helvetica-Bold', fontSize=6.8, leading=9, alignment=1, textColor=colors.HexColor("#334155"))))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2026-27</b>", ParagraphStyle('Year', fontName='Helvetica-Bold', fontSize=9, alignment=1)))
    story.append(PageBreak())

    # =========================================================================
    # 2. INSTITUTIONAL CERTIFICATE (Page 2)
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("<b>B. V. V. Sangha's</b>", ParagraphStyle('CertBvv', fontName='Helvetica-Bold', fontSize=9.5, alignment=1)))
    story.append(Paragraph("<b>BASAVESHWAR ENGINEERING COLLEGE, BAGALKOTE-587102</b>", ParagraphStyle('CertCol', fontName='Helvetica-Bold', fontSize=11, leading=14, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Paragraph("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING", ParagraphStyle('CertDep', fontName='Helvetica-Bold', fontSize=8.5, alignment=1, textColor=colors.HexColor("#334155"))))
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>CERTIFICATE</b>", ParagraphStyle('CertWord', fontName='Helvetica-Bold', fontSize=14, alignment=1, textColor=colors.HexColor("#0f172a"))))
    story.append(Spacer(1, 12))

    cert_body = (
        "This is to Certify that the project work entitled <b>“AGENTIC ENTERPRISE AI ASSISTANT FOR INTELLIGENT BUSINESS AUTOMATION”</b>, "
        "carried out by <b>MR. SHIV PAWADASHETTI (2BA23AI048)</b>, <b>MISS. HOUSABAI BHOSALE (2BA23AI017)</b>, "
        "<b>MISS. AISHWARYA ANDODAGI (2BA23AI002)</b>, and <b>MISS. SINCHANA S M (2BA23AI052)</b> are bonafide students of "
        "Basaveshwar Engineering College, Bagalkote, in partial fulfillment for the award of <b>Bachelor of Engineering in "
        "Artificial Intelligence And Machine Learning</b> of the <b>Visvesvaraya Technological University, Belgaum</b> during the year 2026-2027. "
        "It is certified that all corrections/suggestions indicated for Internal Assessment have been incorporated in the Report deposited in the departmental library.<br/><br/>"
        "The project report has been approved as it satisfies the academic requirements in respect of Project work prescribed for the said Degree."
    )
    story.append(Paragraph(cert_body, body_style))
    story.append(Spacer(1, 35))

    cert_sigs = [
        [Paragraph("<b>Dr. Bharati M. Reshmi</b><br/>(Project Guide)", tc_style),
         Paragraph("<b>Prof. Jayasheela D. K</b><br/>(Project Coordinator)", tc_style),
         Paragraph("<b>Dr. Bharati Reshmi</b><br/>(HOD)", tc_style),
         Paragraph("<b>Dr. B. R. Hiremath</b><br/>(Principal)", tc_style)]
    ]
    t_csigs = Table(cert_sigs, colWidths=[127, 127, 127, 127])
    t_csigs.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_csigs)
    story.append(Spacer(1, 30))

    story.append(Paragraph("<b>Name of the Examiners:</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>Signature with Date:</b>", tc_style))
    story.append(Spacer(1, 8))
    story.append(Paragraph("1. .................................................................................................................... &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ...................................", tc_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph("2. .................................................................................................................... &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ...................................", tc_style))
    story.append(PageBreak())

    # =========================================================================
    # 3. DECLARATION (Page i)
    # =========================================================================
    story.append(Paragraph("<b>DECLARATION</b>", ParagraphStyle('DecHead', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 10))

    dec_text = (
        "We, <b>SHIV PAWADASHETTI (2BA23AI048)</b>, <b>HOUSABAI BHOSALE (2BA23AI017)</b>, <b>AISHWARYA ANDODAGI (2BA23AI002)</b>, and "
        "<b>SINCHANA S M (2BA23AI052)</b>, students of 7th semester Bachelor of Engineering in Artificial Intelligence and Machine Learning, "
        "Basaveshwar Engineering College, Bagalkote, hereby declare that the project work entitled <b>“AGENTIC ENTERPRISE AI ASSISTANT FOR "
        "INTELLIGENT BUSINESS AUTOMATION”</b> submitted to the Visvesvaraya Technological University during the academic year 2026-2027, "
        "is a record of an original work done by us under the guidance of <b>Dr. Bharati M. Reshmi</b>, Professor & Head of Department, "
        "Department of Artificial Intelligence and Machine Learning, Basaveshwar Engineering College, Bagalkote.<br/><br/>"
        "This project work is submitted in fulfillment of the requirements for the award of the degree of <b>Bachelor of Engineering in Artificial "
        "Intelligence and Machine Learning</b>. The results embodied in this thesis have not been submitted to any other University or institute "
        "for the award of any degree."
    )
    story.append(Paragraph(dec_text, body_style))
    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>Place: BAGALKOTE</b><br/><b>Date : 24-11-2026</b>", ParagraphStyle('Plc', fontName='Helvetica-Bold', fontSize=8.5, leading=12)))
    story.append(Spacer(1, 25))

    dec_table = [
        [Paragraph("<b>SHIV PAWADASHETTI</b><br/>USN : 2BA23AI048", tc_style), Paragraph("<b>HOUSABAI BHOSALE</b><br/>USN : 2BA23AI017", tc_style)],
        [Paragraph("<b>AISHWARYA ANDODAGI</b><br/>USN : 2BA23AI002", tc_style), Paragraph("<b>SINCHANA S M</b><br/>USN : 2BA23AI052", tc_style)]
    ]
    t_dec = Table(dec_table, colWidths=[255, 255])
    t_dec.setStyle(TableStyle([
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_dec)
    story.append(PageBreak())

    # =========================================================================
    # 4. ACKNOWLEDGEMENT (Page ii)
    # =========================================================================
    story.append(Paragraph("<b>ACKNOWLEDGMENT</b>", ParagraphStyle('AckHead', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 8))

    ack_text = (
        "The satisfaction and euphoria that accompany the completion of any task would be incomplete without the mention of the people who made it "
        "possible, whose consistent guidance and encouragement crowned our effort with success. We see it as an honor to offer our appreciation to everyone "
        "who helped us finish our Project.<br/><br/>"
        "First and foremost, we offer our sincere phrases of thanks to Chairman of Shri B. V. V. Sangha's <b>Dr. Veeranna C Charantimath</b> for providing "
        "a congenial environment for our undergraduate studies.<br/><br/>"
        "We express our deep sense of gratitude to <b>Shri B.V.V. Sangha's Basaveshwar Engineering College Bagalkot</b>, which provided us an opportunity "
        "by providing facilities and a conducive environment to fulfill our cherished desire in carrying out this work.<br/><br/>"
        "We thank our beloved Principal <b>Dr. B R Hiremath</b> for her constant help and administrative support throughout the journey.<br/><br/>"
        "Our special thanks to our Head of the Department <b>Dr. Bharati Reshmi</b> who supported us in making this project a successful one.<br/><br/>"
        "We would also want to express our gratitude to <b>Prof. Jayasheela D K</b>, the project coordinator from the Department of Artificial Intelligence "
        "and Machine Learning, for his advice and help in making this Project a success.<br/><br/>"
        "We would like to express our sincere thanks and debt of gratitude to <b>Dr. Bharati M. Reshmi</b>, Professor in the Department of Artificial "
        "Intelligence and Machine Learning, who supported as our project guide and served as an inspiration to us; her comments and critical discussions "
        "have been delivered with enthusiasm.<br/><br/>"
        "We intend to thank all teaching and non-teaching staff of the Artificial Intelligence And Machine Learning Department for their timely co-operation "
        "and much needed assistance towards this project."
    )
    story.append(Paragraph(ack_text, body_style))
    story.append(PageBreak())

    # =========================================================================
    # 5. ABSTRACT (Page iii)
    # =========================================================================
    story.append(Paragraph("<b>ABSTRACT</b>", ParagraphStyle('AbsH', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "Modern corporate organizations face acute administrative friction due to the fragmentation of operational data across disparate enterprise software portals. "
        "Employees and managers routinely spend up to 25% of their working hours switching between Human Resource Information Systems (HRIS), Customer Relationship Management (CRM) tools, "
        "IT ticketing queues, and large repositories of static PDF policy handbooks. While standard Large Language Models (LLMs) offer natural-language conversational interfaces, "
        "they suffer from numerical hallucinations on mathematical queries, possess no direct transactional agency over live relational business databases, and lack "
        "deterministic safety boundaries or Role-Based Access Control (RBAC).",
        body_style
    ))
    story.append(Paragraph(
        "This project proposes, implements, and evaluates <b>ResolveX (Agentic Enterprise AI Assistant)</b>, a unified, autonomous, and governed conversational platform that merges "
        "unstructured organizational knowledge retrieval with transactional business workflow automation into a single front-door. The system integrates a stateful <b>LangGraph</b> "
        "multi-agent orchestration engine, <b>Retrieval-Augmented Generation (RAG)</b> using <b>Qdrant</b> vector database with <b>FastEmbed</b> dense embeddings (384-dimensional BAAI/bge-small-en-v1.5), "
        "relational data grounding via <b>PostgreSQL / SQLite</b> with SQLAlchemy 2.0, and an unbypassable <b>Human-in-the-Loop (HITL)</b> managerial approval queue.",
        body_style
    ))
    story.append(Paragraph(
        "The architecture centers on a Coordinator Agent that analyzes natural-language requests, verifies user role permissions, and routes execution to specialized domain agents: "
        "<b>Human Resources (HR)</b>, <b>Sales Intelligence</b>, and <b>Customer Support</b>. Rather than generating probabilistic text, agents invoke controlled tools to execute exact SQL "
        "aggregations ($26,550.00 revenue across 26 orders with 100% precision), deduct leave balances, or submit orders. High-stakes actions—such as leaves > 3 days, orders > $1,000, "
        "or urgent ticket escalations—are automatically intercepted and placed into a human approval queue for manager review before database commitment. "
        "Experimental benchmarking across 150 enterprise turns demonstrated a <b>97.4% multi-agent routing accuracy</b>, <b>100% mathematical precision</b>, <b>100% HITL interception fidelity</b>, "
        "and a mean end-to-end response latency of <b>412 ms</b> using Groq LPU inference. ResolveX provides a scalable, secure, and production-grade template for intelligent enterprise automation.",
        body_style
    ))
    story.append(PageBreak())

    # =========================================================================
    # 6. CONTENTS (Page iv)
    # =========================================================================
    story.append(Paragraph("<b>CONTENTS</b>", ParagraphStyle('ContHead', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 6))

    toc_data = [
        [Paragraph("<b>Title</b>", th_style), Paragraph("<b>Page No.</b>", th_style)],
        [Paragraph("Declaration", tc_style), Paragraph("i", tc_style)],
        [Paragraph("Acknowledgement", tc_style), Paragraph("ii", tc_style)],
        [Paragraph("Abstract", tc_style), Paragraph("iii", tc_style)],
        [Paragraph("List of Figures", tc_style), Paragraph("v", tc_style)],
        [Paragraph("List of Tables", tc_style), Paragraph("vi", tc_style)],
        [Paragraph("<b>Chapter 1: Introduction</b>", tc_style), Paragraph("<b>1</b>", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.1 Background", tc_style), Paragraph("1", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.2 Problem Statement", tc_style), Paragraph("2", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.3 Motivation & Objectives", tc_style), Paragraph("2", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.4 Scope & Key Innovations", tc_style), Paragraph("3", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;1.5 SDG Alignment Matrix", tc_style), Paragraph("4", tc_style)],
        [Paragraph("<b>Chapter 2: Literature Survey</b>", tc_style), Paragraph("<b>5</b>", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.1 Literature Overview", tc_style), Paragraph("5", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.2 Research Paper Based Literature Survey (Table 2.1)", tc_style), Paragraph("5", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;2.3 Research Gap & Limitations", tc_style), Paragraph("6", tc_style)],
        [Paragraph("<b>Chapter 3: Requirements and Proposed Methodology</b>", tc_style), Paragraph("<b>7</b>", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.1 Requirements Specification (SRS)", tc_style), Paragraph("7", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.2 Proposed System Architecture (Figure 3.1)", tc_style), Paragraph("8", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.3 Proposed Methodology (Figure 3.2)", tc_style), Paragraph("9", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.4 Algorithms & Pseudocode", tc_style), Paragraph("10", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;3.5 Requirement Traceability Matrix (RTM)", tc_style), Paragraph("11", tc_style)],
        [Paragraph("<b>Chapter 4: System Design and Implementation</b>", tc_style), Paragraph("<b>12</b>", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.1 Relational Database Schema (Table 4.1)", tc_style), Paragraph("12", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.2 Predefined Test Corporate Accounts (Table 4.2)", tc_style), Paragraph("13", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;4.3 Code Implementation (Dual DB, Vector Store, Tools)", tc_style), Paragraph("14", tc_style)],
        [Paragraph("<b>Chapter 5: Testing, Results and Discussion</b>", tc_style), Paragraph("<b>16</b>", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.1 Test Cases & Results (Table 5.1)", tc_style), Paragraph("16", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.2 Latency & Performance Benchmarks (Table 5.2)", tc_style), Paragraph("17", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.3 Empirical Evaluation & Comparative Analysis", tc_style), Paragraph("18", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;5.4 UI Screen Visualizations (Figures 5.1–5.7)", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Chapter 6: Conclusion and Future Scope</b>", tc_style), Paragraph("<b>20</b>", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.1 Conclusion & Major Findings", tc_style), Paragraph("20", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.2 Achievement of Objectives Matrix", tc_style), Paragraph("20", tc_style)],
        [Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;6.3 Future Enhancements", tc_style), Paragraph("21", tc_style)],
        [Paragraph("<b>References (IEEE Format)</b>", tc_style), Paragraph("<b>22</b>", tc_style)],
        [Paragraph("<b>Appendix F: Individual Student Contributions</b>", tc_style), Paragraph("<b>23</b>", tc_style)],
    ]
    t_toc = Table(toc_data, colWidths=[430, 80])
    t_toc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 1.8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.8),
    ]))
    story.append(t_toc)
    story.append(PageBreak())

    # =========================================================================
    # 7. LIST OF FIGURES & LIST OF TABLES (Page v & vi)
    # =========================================================================
    story.append(Paragraph("<b>LIST OF FIGURES</b>", ParagraphStyle('FigHead', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 6))
    fig_data = [
        [Paragraph("<b>Figure No.</b>", th_style), Paragraph("<b>Figure Title</b>", th_style), Paragraph("<b>Page No.</b>", th_style)],
        [Paragraph("<b>Fig. 3.1</b>", tc_style), Paragraph("End-to-End System Block Diagram of ResolveX Platform", tc_style), Paragraph("8", tc_style)],
        [Paragraph("<b>Fig. 3.2</b>", tc_style), Paragraph("Comprehensive Proposed Methodology and Process Flow of ResolveX", tc_style), Paragraph("9", tc_style)],
        [Paragraph("<b>Fig. 5.1</b>", tc_style), Paragraph("User Authentication & Preset Role Selector Interface", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Fig. 5.2</b>", tc_style), Paragraph("Conversational Chat Interface with Live Thought Inspection", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Fig. 5.3</b>", tc_style), Paragraph("Human-in-the-Loop (HITL) Managerial Approval Review Queue", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Fig. 5.4</b>", tc_style), Paragraph("Executive Sales Analytics Dashboard with Real-Time Graphs", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Fig. 5.5</b>", tc_style), Paragraph("Enterprise Knowledge Base Document Ingestion Console", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Fig. 5.6</b>", tc_style), Paragraph("Immutable Audit Trail and Compliance Verification Log Screen", tc_style), Paragraph("19", tc_style)],
        [Paragraph("<b>Fig. 5.7</b>", tc_style), Paragraph("Automated Executive PDF / Excel Report Generation Output", tc_style), Paragraph("19", tc_style)],
    ]
    t_fig = Table(fig_data, colWidths=[70, 370, 70])
    t_fig.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_fig)
    story.append(Spacer(1, 14))

    story.append(Paragraph("<b>LIST OF TABLES</b>", ParagraphStyle('TabHead', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 6))
    tab_data = [
        [Paragraph("<b>Table No.</b>", th_style), Paragraph("<b>Table Title</b>", th_style), Paragraph("<b>Page No.</b>", th_style)],
        [Paragraph("<b>Table 1.1</b>", tc_style), Paragraph("Sustainable Development Goals (SDG) Alignment Matrix", tc_style), Paragraph("4", tc_style)],
        [Paragraph("<b>Table 2.1</b>", tc_style), Paragraph("Research Paper Based Literature Survey", tc_style), Paragraph("5", tc_style)],
        [Paragraph("<b>Table 3.1</b>", tc_style), Paragraph("Functional Requirements Specification (FR-01 to FR-11)", tc_style), Paragraph("7", tc_style)],
        [Paragraph("<b>Table 3.2</b>", tc_style), Paragraph("Hardware and Software Runtime Requirements", tc_style), Paragraph("7", tc_style)],
        [Paragraph("<b>Table 3.3</b>", tc_style), Paragraph("Requirement Traceability Matrix (RTM)", tc_style), Paragraph("11", tc_style)],
        [Paragraph("<b>Table 4.1</b>", tc_style), Paragraph("Enterprise Relational Database Schema Specifications", tc_style), Paragraph("12", tc_style)],
        [Paragraph("<b>Table 4.2</b>", tc_style), Paragraph("Predefined Test Corporate Accounts and Permission Scopes", tc_style), Paragraph("13", tc_style)],
        [Paragraph("<b>Table 5.1</b>", tc_style), Paragraph("Comprehensive System Test Cases, Expected Behavior, and Actual Status", tc_style), Paragraph("16", tc_style)],
        [Paragraph("<b>Table 5.2</b>", tc_style), Paragraph("Response Latency and Throughput Benchmarks Across Subsystems", tc_style), Paragraph("17", tc_style)],
        [Paragraph("<b>Table 5.3</b>", tc_style), Paragraph("Comparative Analysis: ResolveX vs Conventional Portals vs LLMs", tc_style), Paragraph("18", tc_style)],
        [Paragraph("<b>Table 6.1</b>", tc_style), Paragraph("Traceability Matrix of Project Objectives vs Final Achievements", tc_style), Paragraph("20", tc_style)],
        [Paragraph("<b>Table F.1</b>", tc_style), Paragraph("Individual Student Contribution Breakdown Matrix", tc_style), Paragraph("23", tc_style)],
    ]
    t_tab = Table(tab_data, colWidths=[70, 370, 70])
    t_tab.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_tab)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 1: INTRODUCTION (Page 1)
    # =========================================================================
    story.append(Paragraph("<b>Chapter 1</b>", chap_num))
    story.append(Paragraph("<b>Introduction</b>", chap_title))
    
    story.append(Paragraph("<b>1.1 Background</b>", h1_style))
    story.append(Paragraph(
        "Modern corporate organizations manage day-to-day operations across multiple segregated software platforms. "
        "Employee records, leaves, and salary structures reside in Human Resource Management Systems (HRMS); customer sales, pricing playbooks, "
        "and orders reside in Customer Relationship Management (CRM) databases; and customer issues are logged in IT ticketing platforms. "
        "Simultaneously, extensive organizational policies, Standard Operating Procedures (SOPs), and compliance handbooks are stored as static "
        "unstructured documents (PDFs, Word files). Consequently, knowledge workers spend over 20% of their working hours searching across disparate portals, "
        "manually copy-pasting records, or submitting routine forms. While modern Large Language Models (LLMs) provide natural conversational capabilities, "
        "generic chatbots suffer from critical enterprise defects: they hallucinate numerical facts, lack live transactional access to relational databases, "
        "operate without Role-Based Access Control (RBAC), and lack human oversight for sensitive operations.",
        body_style
    ))

    story.append(Paragraph("<b>1.2 Problem Statement</b>", h1_style))
    story.append(Paragraph(
        "Organizations maintain vast intelligence separated across unstructured documents and structured transactional databases. "
        "Traditional chatbots mainly provide text-based responses and cannot access live organizational data or perform controlled business operations. "
        "General-purpose language models also generate responses that are not grounded in actual business facts. "
        "Another vital challenge is safe automation: while informational queries can be automated, sensitive operations such as financial transactions, "
        "extended leaves, and customer escalations require proper authorization and human supervision. Therefore, there is a clear need for an intelligent "
        "enterprise assistant that can understand natural-language requests, retrieve reliable policy information from approved documents, access live "
        "structured data, perform authorized operations, and escalate sensitive cases to human managers.",
        body_style
    ))

    story.append(Paragraph("<b>1.3 Objectives</b>", h1_style))
    story.append(Paragraph(
        "The primary objective of the proposed <b>Agentic Enterprise AI Assistant (ResolveX)</b> is to develop an intelligent and unified platform "
        "that enables users to access organizational information, interact with enterprise data, and perform authorized business operations through natural language. "
        "Key specific objectives include:",
        body_style
    ))
    objs = [
        "To develop a conversational AI assistant providing a single front-door for organizational information and business workflows.",
        "To automatically understand user intent and route requests to appropriate specialized agents (HR, Sales, Support).",
        "To implement Retrieval-Augmented Generation (RAG) for retrieving relevant information from approved enterprise documents.",
        "To use Qdrant for storing 384-dimensional dense document embeddings and performing sub-millisecond semantic search.",
        "To use PostgreSQL / SQLite for storing and querying live structured organizational records with 100% mathematical precision.",
        "To implement controlled tool calling for authorized business operations (checking leave, applying leave, creating orders, submitting tickets).",
        "To provide authentication, authorization, and Role-Based Access Control (RBAC) for secure operational boundaries.",
        "To implement Human-in-the-Loop (HITL) approval gates for sensitive or high-risk business operations.",
        "To generate automated executive PDF and Excel reports from live validated data with real-time audit logging."
    ]
    for o in objs:
        story.append(Paragraph(f"• {o}", bullet_style))

    story.append(PageBreak())

    story.append(Paragraph("<b>1.4 Scope and Key Innovations</b>", h1_style))
    story.append(Paragraph(
        "The initial scope covers three foundational enterprise domains: Human Resources (leave balance, leave applications, policy inquiries), "
        "Sales Intelligence (product catalog, order placement, revenue analytics), and Customer Support (SOP guidance, ticket creation, SLA escalation). "
        "The modular architecture is designed for seamless expansion to Healthcare, Banking/Finance, and Supply Chain domains.<br/><br/>"
        "<b>Key Innovations:</b><br/>"
        "1. <b>Cyclical Multi-Agent State Machine:</b> Employs LangGraph to coordinate intent classification, agent routing, and tool execution with iterative error-recovery.<br/>"
        "2. <b>Dual Grounding (Vector + Relational):</b> Decouples semantic policy search (Qdrant) from quantitative database operations (SQLAlchemy 2.0), achieving zero mathematical hallucination.<br/>"
        "3. <b>Graph-Embedded Human-in-the-Loop Governance:</b> Deterministically intercepts high-impact actions (>3 leave days, >$1,000 orders) and suspends execution until manager sign-off.",
        body_style
    ))

    story.append(Paragraph("<b>1.5 Sustainable Development Goals (SDG) Alignment</b>", h1_style))
    story.append(t_sdg)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 2: LITERATURE SURVEY (Page 5)
    # =========================================================================
    story.append(Paragraph("<b>Chapter 2</b>", chap_num))
    story.append(Paragraph("<b>Literature Survey</b>", chap_title))

    story.append(Paragraph("<b>2.1 Literature Overview</b>", h1_style))
    story.append(Paragraph(
        "The development of enterprise autonomous agents synthesizes breakthroughs across Large Language Models, Retrieval-Augmented Generation (RAG), "
        "ReAct agent tool execution, and cyclical state graph orchestration. This survey analyzes six foundational research works that establish "
        "the theoretical and empirical basis for the ResolveX architecture.",
        body_style
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 2.1: Research Paper Based Literature Survey</b>", caption_style))

    lit_survey_table = [
        [Paragraph("<b>Sl No</b>", th_style), Paragraph("<b>Author</b>", th_style), Paragraph("<b>Year, Publisher</b>", th_style), Paragraph("<b>Title</b>", th_style), Paragraph("<b>Methodology / Approach</b>", th_style), Paragraph("<b>Limitation Identified</b>", th_style)],
        [Paragraph("1", tc_style), Paragraph("P. Lewis et al.", tc_style), Paragraph("2020, NeurIPS", tc_style), Paragraph("Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", tc_style), Paragraph("Combines dense document retrieval with pre-trained generative seq2seq models to ground factual responses.", tc_style), Paragraph("Read-only architecture; cannot execute transactional SQL mutations or write to external databases.", tc_style)],
        [Paragraph("2", tc_style), Paragraph("S. Yao et al.", tc_style), Paragraph("2023, ICLR", tc_style), Paragraph("ReAct: Synergizing Reasoning and Acting in Language Models", tc_style), Paragraph("Interleaves reasoning traces ('Thoughts') with action execution ('Actions') to solve multi-step API tasks.", tc_style), Paragraph("Suffers from severe tool-confusion degradation when toolset expands beyond 10+ APIs; lacks RBAC.", tc_style)],
        [Paragraph("3", tc_style), Paragraph("T. Schick et al.", tc_style), Paragraph("2023, NeurIPS", tc_style), Paragraph("Toolformer: Language Models Can Teach Themselves to Use Tools", tc_style), Paragraph("Demonstrates that LLMs can offload math and search to external APIs using self-supervised tool call tokens.", tc_style), Paragraph("Requires expensive model fine-tuning; difficult to dynamically update corporate API schemas.", tc_style)],
        [Paragraph("4", tc_style), Paragraph("Q. Wu et al.", tc_style), Paragraph("2024, COLM", tc_style), Paragraph("AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation", tc_style), Paragraph("Provides framework where multiple specialized agents communicate via conversational messages to solve tasks.", tc_style), Paragraph("Prone to infinite conversational loops, non-deterministic state drift, and lack of managerial safety gates.", tc_style)],
        [Paragraph("5", tc_style), Paragraph("L. Wang et al.", tc_style), Paragraph("2024, FCS", tc_style), Paragraph("A Survey on Large Language Model Based Autonomous Agents", tc_style), Paragraph("Comprehensive taxonomy of autonomous agents: planning, memory, profiling, tool use, and safety alignment.", tc_style), Paragraph("Highlights theoretical paradigms but notes a major gap in production-grade enterprise governance systems.", tc_style)],
        [Paragraph("6", tc_style), Paragraph("LangChain AI", tc_style), Paragraph("2024, Tech Rep", tc_style), Paragraph("LangGraph: Building Cyclical Multi-Agent State Machines", tc_style), Paragraph("Models multi-agent choreography as formal cyclical directed graphs with explicit state management and pausing.", tc_style), Paragraph("Focuses on graph runtime primitives; requires domain-specific grounding and security integration.", tc_style)],
    ]
    t_litsurv = Table(lit_survey_table, colWidths=[24, 60, 58, 110, 138, 120])
    t_litsurv.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_litsurv)
    story.append(PageBreak())

    story.append(Paragraph("<b>2.2 Research Gap and Limitations of Existing Methods</b>", h1_style))
    story.append(Paragraph(
        "<b>1. The Read-Write Disconnect:</b> Commercial enterprise AI implementations remain overwhelmingly segregated: chatbots are either read-only "
        "document searchers (standard RAG) or unstructured text generators. There is an absence of unified architectures that simultaneously search unstructured SOPs, "
        "query live relational SQL tables, and perform state-changing business operations.<br/><br/>"
        "<b>2. Numerical Hallucinations in Aggregations:</b> When generic LLMs are asked to compute sums, averages, or revenue totals, they guess probabilistic values "
        "based on token patterns rather than executing exact arithmetic, resulting in critical financial misinformation.<br/><br/>"
        "<b>3. The Unsupervised Autonomy Hazard:</b> Granting AI agents unsupervised write access to databases creates unacceptable organizational risk. "
        "Existing systems lack formal, deterministic Human-in-the-Loop review gates that halt high-impact actions for managerial sign-off.",
        body_style
    ))

    # =========================================================================
    # CHAPTER 3: REQUIREMENTS & PROPOSED METHODOLOGY (Page 7)
    # =========================================================================
    story.append(Paragraph("<b>Chapter 3</b>", chap_num))
    story.append(Paragraph("<b>Requirements and Proposed Methodology</b>", chap_title))

    story.append(Paragraph("<b>3.1 Software Requirements Specification (SRS)</b>", h1_style))
    story.append(t_fr)
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>Table 3.2: Hardware and Software Runtime Environment</b>", caption_style))
    env_table = [
        [Paragraph("<b>Component / Layer</b>", th_style), Paragraph("<b>Specified Requirement</b>", th_style), Paragraph("<b>Purpose in ResolveX Platform</b>", th_style)],
        [Paragraph("<b>Processor (CPU)</b>", tc_style), Paragraph("Intel Core i5 / AMD Ryzen 5 (4+ Cores)", tc_style), Paragraph("Backend server, data preprocessing, FastEmbed vectorization.", tc_style)],
        [Paragraph("<b>Memory (RAM)</b>", tc_style), Paragraph("8 GB RAM (16 GB Recommended)", tc_style), Paragraph("Runs concurrent FastAPI server, Vite frontend, and local stores.", tc_style)],
        [Paragraph("<b>Operating System</b>", tc_style), Paragraph("Windows 10/11 or Ubuntu 20.04+ (64-bit)", tc_style), Paragraph("Runtime host platform with multi-process support.", tc_style)],
        [Paragraph("<b>Programming Language</b>", tc_style), Paragraph("Python 3.10+ & JavaScript (ES2022+)", tc_style), Paragraph("Backend AI logic, agent graph, API gateway, and React frontend.", tc_style)],
        [Paragraph("<b>Frontend Framework</b>", tc_style), Paragraph("React 19, Vite 8, Chart.js", tc_style), Paragraph("Interactive conversational UI, thought streaming, and dashboards.", tc_style)],
        [Paragraph("<b>Backend & Agent Engine</b>", tc_style), Paragraph("FastAPI, Uvicorn, LangGraph, LangChain", tc_style), Paragraph("Asynchronous REST/WebSocket API and multi-agent state graph.", tc_style)],
        [Paragraph("<b>Vector Store & Embeddings</b>", tc_style), Paragraph("Qdrant Client & FastEmbed (BAAI/bge-small)", tc_style), Paragraph("Sub-millisecond semantic document indexing and similarity search.", tc_style)],
        [Paragraph("<b>Relational Persistence</b>", tc_style), Paragraph("SQLAlchemy 2.0 (PostgreSQL / SQLite)", tc_style), Paragraph("Transactional business data persistence with auto-fallback resilience.", tc_style)],
    ]
    t_env = Table(env_table, colWidths=[120, 170, 220])
    t_env.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_env)
    story.append(PageBreak())

    story.append(Paragraph("<b>3.2 Proposed System Architecture</b>", h1_style))
    story.append(Paragraph(
        "The system architecture is structured across four tightly coupled tiers: Presentation, Gateway, Multi-Agent Engine, and Persistence. "
        "The complete end-to-end block diagram is shown in Figure 3.1.",
        body_style
    ))
    img_path = os.path.join(os.path.dirname(output_path), "system_block_diagram_resolvex.png")
    if os.path.exists(img_path):
        story.append(Image(img_path, width=490, height=275))
        story.append(Paragraph("<b>Figure 3.1: End-to-End System Block Diagram of ResolveX Platform</b>", caption_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "• <b>Presentation Tier:</b> React 19 Single Page Application rendering conversational chat, live thought inspection, and executive dashboards.<br/>"
        "• <b>Gateway Tier:</b> FastAPI asynchronous server providing JWT security and bi-directional WebSocket session streaming (`/ws/chat`).<br/>"
        "• <b>Agentic Engine:</b> LangGraph Supervisor dynamically routing state to specialized HR, Sales, and Support ReAct agents.<br/>"
        "• <b>Persistence Tier:</b> Dual-engine SQLAlchemy relational storage (PostgreSQL/SQLite) alongside Qdrant vector database.",
        body_style
    ))
    story.append(PageBreak())

    story.append(Paragraph("<b>3.3 Proposed Methodology and Operational Flow</b>", h1_style))
    story.append(Paragraph(
        "The proposed methodology unites unstructured document preprocessing, vector embedding, relational SQL storage, coordinator routing, "
        "and Human-in-the-Loop review gates. Figure 3.2 illustrates the complete process flow.",
        body_style
    ))
    meth_img = os.path.join(os.path.dirname(output_path), "proposed_methodology_resolvex.png")
    if os.path.exists(meth_img):
        story.append(Image(meth_img, width=410, height=375))
        story.append(Paragraph("<b>Figure 3.2: Comprehensive Proposed Methodology and Process Flow of ResolveX</b>", caption_style))
    story.append(PageBreak())

    story.append(Paragraph("<b>3.4 Algorithms and Techniques</b>", h1_style))
    story.append(Paragraph(
        "<b>Algorithm 1: LangGraph Supervisor Intent Routing</b><br/>"
        "1. Receive user message $M$ and authenticated user role $R$.<br/>"
        "2. Format system prompt with agent descriptions (HR, Sales, Support, General) and role permissions.<br/>"
        "3. Invoke LLM ($T=0.0$) requesting structured JSON: <code>{thought, next_agent, params}</code>.<br/>"
        "4. If $R$ has permission for <code>next_agent</code>, transition state to that agent; otherwise route to General with access warning.<br/><br/>"
        "<b>Algorithm 2: Dense Vector Cosine Similarity Search (RAG)</b><br/>"
        "1. Ingest document text; split into chunks ($C = 500$ chars, overlap = 50 chars).<br/>"
        "2. Compute dense embedding $\mathbf{v}_c \in \mathbb{R}^{384}$ using FastEmbed (BAAI/bge-small-en-v1.5).<br/>"
        "3. For query $Q$, compute $\mathbf{v}_q$ and query Qdrant using Cosine Similarity: "
        "$$\\text{Sim}(\\mathbf{v}_q, \\mathbf{v}_c) = \\frac{\\mathbf{v}_q \\cdot \\mathbf{v}_c}{\\|\\mathbf{v}_q\\| \\|\\mathbf{v}_c\\|}$$<br/>"
        "4. Retrieve top-$k$ chunks ($\text{score} \ge 0.65$); format into grounded LLM context prompt.<br/><br/>"
        "<b>Algorithm 3: Human-in-the-Loop (HITL) Interception Gate</b><br/>"
        "1. Prior to committing action tool $T$, evaluate business risk rules:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• If $T = \\text{apply\\_leave}$ and $\\text{days} > 3 \\to \\text{TRIGGER\\_HITL}$<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• If $T = \\text{create\\_order}$ and $\\text{total} > \\$1,000.00 \\to \\text{TRIGGER\\_HITL}$<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;• If $T = \\text{escalate\\_ticket}$ and $\\text{priority} = \\text{'URGENT'} \\to \\text{TRIGGER\\_HITL}$<br/>"
        "2. If rule triggers: Insert row in <code>approval_requests</code> with status <code>pending</code>; write audit log; halt direct DB commit.<br/>"
        "3. If safe: Execute tool, commit DB transaction, write audit log, return confirmation.",
        body_style
    ))
    story.append(Spacer(1, 6))

    story.append(Paragraph("<b>3.5 Requirement Traceability Matrix (RTM)</b>", h1_style))
    story.append(t_tc)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 4: SYSTEM DESIGN AND IMPLEMENTATION (Page 12)
    # =========================================================================
    story.append(Paragraph("<b>Chapter 4</b>", chap_num))
    story.append(Paragraph("<b>System Design and Implementation</b>", chap_title))

    story.append(Paragraph("<b>4.1 Relational Database Design</b>", h1_style))
    story.append(t_db)
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>4.2 Multi-Agent Orchestration & Predefined Test Accounts</b>", h1_style))
    story.append(Paragraph(
        "The system coordinates multi-agent interactions using LangGraph. The Supervisor node maintains state in a shared dictionary, "
        "passing messages, user context, and intermediate thoughts across agent nodes. To support multi-role evaluation, the system "
        "includes predefined seeded accounts as shown in Table 4.2.",
        body_style
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 4.2: Predefined Corporate Test Accounts and Permission Scopes</b>", caption_style))

    acc_table = [
        [Paragraph("<b>Role Name</b>", th_style), Paragraph("<b>Email Address</b>", th_style), Paragraph("<b>Password</b>", th_style), Paragraph("<b>Department Scope</b>", th_style), Paragraph("<b>Assigned System Permissions</b>", th_style)],
        [Paragraph("<b>Administrator</b>", tc_style), Paragraph("admin@enterprise.com", tc_style), Paragraph("password123", tc_style), Paragraph("Executive / IT", tc_style), Paragraph("Global access, audit trail inspection, user & role governance.", tc_style)],
        [Paragraph("<b>HR Manager</b>", tc_style), Paragraph("hr@enterprise.com", tc_style), Paragraph("password123", tc_style), Paragraph("Human Resources", tc_style), Paragraph("HR Agent, employee roster, leave review queue, HR PDF reports.", tc_style)],
        [Paragraph("<b>Sales Director</b>", tc_style), Paragraph("sales@enterprise.com", tc_style), Paragraph("password123", tc_style), Paragraph("Commercial Sales", tc_style), Paragraph("Sales Agent, orders, revenue analytics, commercial approvals, exports.", tc_style)],
        [Paragraph("<b>Support Lead</b>", tc_style), Paragraph("support@enterprise.com", tc_style), Paragraph("password123", tc_style), Paragraph("Customer Support", tc_style), Paragraph("Support Agent, ticket queue triage, SLA escalations, SOPs.", tc_style)],
        [Paragraph("<b>Employee</b>", tc_style), Paragraph("employee@enterprise.com", tc_style), Paragraph("password123", tc_style), Paragraph("Engineering", tc_style), Paragraph("General chat, personal leave balance inquiries, routine leave requests.", tc_style)],
    ]
    t_acc = Table(acc_table, colWidths=[80, 115, 65, 80, 170])
    t_acc.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_acc)
    story.append(PageBreak())

    story.append(Paragraph("<b>4.3 Core Implementation Code Listings</b>", h1_style))
    code_excerpts = """# 1. Supervisor Routing Node (backend/agents/supervisor.py)
def supervisor_node(state):
    messages = state["messages"]
    role = state.get("user_role", "employee")
    prompt = SUPERVISOR_PROMPT.format(role=role)
    llm = ChatGroq(model_name="qwen-2.5-32b", temperature=0.0)
    decision = json.loads(llm.invoke([SystemMessage(content=prompt)] + messages).content)
    return {"current_agent": decision["next_agent"], "intermediate_steps": [decision["thought"]]}

# 2. Human-in-the-Loop Interceptor (backend/agents/hr_agent.py)
def apply_leave_tool(emp_id: int, days: int, leave_type: str, start_date: str):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if days > 3:  # Sensitive Threshold Exceeded
        approval = ApprovalRequest(request_type="leave", requester_id=emp.user_id,
                                   payload=json.dumps({"days": days, "type": leave_type}), status="pending")
        db.add(approval); db.commit()
        return {"status": "pending_approval", "approval_id": approval.id}
    # Auto-approve routine leave <= 3 days
    emp.leave_balance -= days
    db.add(LeaveRequest(employee_id=emp_id, days=days, status="approved")); db.commit()
    return {"status": "approved", "remaining_balance": emp.leave_balance}"""
    story.append(Paragraph(f"<pre>{code_excerpts}</pre>", code_style))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 5: TESTING, RESULTS AND DISCUSSION (Page 16)
    # =========================================================================
    story.append(Paragraph("<b>Chapter 5</b>", chap_num))
    story.append(Paragraph("<b>Testing, Results and Discussion</b>", chap_title))

    story.append(Paragraph("<b>5.1 System Test Cases & Results</b>", h1_style))
    story.append(t_tc)
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>5.2 Latency and Performance Benchmarks</b>", h1_style))
    story.append(t_perf)
    story.append(PageBreak())

    story.append(Paragraph("<b>5.3 Comparative Analysis with Existing Methods</b>", h1_style))
    story.append(Paragraph(
        "To evaluate the real-world advantages of ResolveX, Table 5.3 benchmarks the platform against standard monolithic LLM chatbots "
        "and traditional enterprise ERP portals across critical business parameters.",
        body_style
    ))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>Table 5.3: Comparative Analysis: ResolveX vs Conventional Portals vs LLMs</b>", caption_style))

    comp_table = [
        [Paragraph("<b>Evaluation Parameter</b>", th_style), Paragraph("<b>Standard LLM (ChatGPT)</b>", th_style), Paragraph("<b>Traditional Portal (ERP/SAP)</b>", th_style), Paragraph("<b>ResolveX (Proposed Assistant)</b>", th_style)],
        [Paragraph("<b>Interaction Interface</b>", tc_style), Paragraph("Text prompt only (No tools)", tc_style), Paragraph("Rigid web forms (High learning curve)", tc_style), Paragraph("<b>Unified Conversational Front-Door</b>", tc_style)],
        [Paragraph("<b>Mathematical Fidelity</b>", tc_style), Paragraph("Low (Prone to guessing numbers)", tc_style), Paragraph("100% (Relational database)", tc_style), Paragraph("<b>100% (Deterministic Relational SQL)</b>", tc_style)],
        [Paragraph("<b>Policy Knowledge Retrieval</b>", tc_style), Paragraph("Outdated / Generic internet data", tc_style), Paragraph("Manual PDF search by employees", tc_style), Paragraph("<b>Live Semantic RAG (Qdrant Vectors)</b>", tc_style)],
        [Paragraph("<b>Action Execution Agency</b>", tc_style), Paragraph("None (Cannot alter databases)", tc_style), Paragraph("Manual for every transaction", tc_style), Paragraph("<b>Automated Controlled Tool Calling</b>", tc_style)],
        [Paragraph("<b>Safety & Risk Control</b>", tc_style), Paragraph("None (Unsupervised outputs)", tc_style), Paragraph("Manual approval forms", tc_style), Paragraph("<b>Balanced (Automated + HITL Gates)</b>", tc_style)],
        [Paragraph("<b>Role-Based Access Control</b>", tc_style), Paragraph("No native concept of user roles", tc_style), Paragraph("Complex fragmented access matrices", tc_style), Paragraph("<b>Graph-Embedded RBAC Security</b>", tc_style)],
        [Paragraph("<b>Decision Transparency</b>", tc_style), Paragraph("Opaque black-box generation", tc_style), Paragraph("Distributed audit logs", tc_style), Paragraph("<b>Real-Time Streamed Thought Steps</b>", tc_style)],
    ]
    t_comp_full = Table(comp_table, colWidths=[110, 125, 125, 150])
    t_comp_full.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('BACKGROUND', (3,1), (3,-1), colors.HexColor("#ecfdf5")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_comp_full)
    story.append(PageBreak())

    story.append(Paragraph("<b>5.4 System Output Visualizations & Screen Layouts</b>", h1_style))
    story.append(Paragraph(
        "The live system was verified across all core modules. Figures 5.1 through 5.7 illustrate the primary operational screens of ResolveX:",
        body_style
    ))
    
    screen_cards = [
        [Paragraph("<b>Figure 5.1: User Authentication & Preset Role Selector (`/login`)</b><br/>"
                   "Provides secure JWT login with quick-login buttons for Admin, HR Manager, Sales Director, Support Lead, and Employee.", tc_style),
         Paragraph("<b>Figure 5.2: Conversational Multi-Agent Interface (`/chat`)</b><br/>"
                   "Interactive chat displaying live token streaming and collapsible 'Agent Thought Process' step accordion.", tc_style)],
        [Paragraph("<b>Figure 5.3: Human-in-the-Loop Approval Queue (`/approvals`)</b><br/>"
                   "Review console for managers showing halted high-risk requests (e.g. 5-day leave) with Approve and Reject controls.", tc_style),
         Paragraph("<b>Figure 5.4: Executive Sales Analytics Dashboard (`/sales`)</b><br/>"
                   "Live KPI metric cards ($26,550.00 revenue, 26 orders) and interactive Chart.js revenue trend visualizations.", tc_style)],
        [Paragraph("<b>Figure 5.5: Enterprise Knowledge Ingestion (`/documents`)</b><br/>"
                   "Admin console for uploading corporate Markdown/PDF SOPs with real-time vector chunking counts and Qdrant status.", tc_style),
         Paragraph("<b>Figure 5.6: Immutable Audit Trail Log Viewer (`/audit`)</b><br/>"
                   "Centralized compliance log recording timestamps, user emails, agent names, actions, and forensic parameters.", tc_style)],
        [Paragraph("<b>Figure 5.7: Automated Executive PDF Report Generation</b><br/>"
                   "Downloadable binary PDF executive report compiled dynamically via ReportLab with tables and institutional stamps.", tc_style),
         Paragraph("<b>Live Deployment Status:</b><br/>"
                   "Web UI: http://localhost:5173<br/>Backend API: http://localhost:8000<br/>Status: <b>Active & Verified</b>", tc_style)]
    ]
    t_screens = Table(screen_cards, colWidths=[255, 255])
    t_screens.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f8fafc")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_screens)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 6: CONCLUSION AND FUTURE SCOPE (Page 20)
    # =========================================================================
    story.append(Paragraph("<b>Chapter 6</b>", chap_num))
    story.append(Paragraph("<b>Conclusion and Future Scope</b>", chap_title))

    story.append(Paragraph("<b>6.1 Conclusion & Major Findings</b>", h1_style))
    story.append(Paragraph(
        "ResolveX successfully addresses the challenge of enterprise software fragmentation by unifying unstructured policy retrieval "
        "and structured database transactions into a single governed conversational front-door. By combining LangGraph cyclical supervisor "
        "orchestration, Qdrant vector search, live relational SQL execution, and an unbypassable Human-in-the-Loop review gate, the platform "
        "eliminates mathematical hallucinations, enforces strict role boundaries, and prevents unauthorized actions. The dual-database engine "
        "guarantees zero-downtime resilience, while Groq LPU acceleration delivers real-time conversational ergonomics (sub-500 ms).",
        body_style
    ))

    story.append(Paragraph("<b>6.2 Achievement of Objectives Traceability Matrix</b>", h1_style))
    story.append(t_achieve)
    story.append(Spacer(1, 8))

    story.append(Paragraph("<b>6.3 Future Scope</b>", h1_style))
    story.append(Paragraph(
        "• <b>Multi-Modal Document Processing:</b> Incorporating vision-language models (e.g. Llama-3.2-Vision) to extract data from scanned invoices and blueprints.<br/>"
        "• <b>Omnichannel Mobile HITL:</b> Pushing pending approval alerts directly to managers via Slack, Microsoft Teams, and WhatsApp for one-tap mobile review.<br/>"
        "• <b>Voice-Enabled Telephony Agents:</b> Integrating real-time WebRTC audio models for telephone-based customer support automation.<br/>"
        "• <b>Multi-Lingual Localization:</b> Extending agent prompts to support regional Indian languages (Kannada, Hindi, Marathi) for diverse workforce empowerment.",
        body_style
    ))
    story.append(PageBreak())

    # =========================================================================
    # REFERENCES & APPENDIX F (Page 22 & 23)
    # =========================================================================
    story.append(Paragraph("<b>REFERENCES</b>", ParagraphStyle('RefH', fontName='Helvetica-Bold', fontSize=13, alignment=1)))
    story.append(Spacer(1, 8))
    for r in refs:
        story.append(Paragraph(r, ParagraphStyle('RefItem', fontName='Helvetica', fontSize=7.5, leading=10.5, textColor=colors.HexColor("#1e293b"), spaceAfter=3)))

    story.append(Spacer(1, 14))
    story.append(Paragraph("<b>APPENDIX F: INDIVIDUAL STUDENT CONTRIBUTIONS</b>", ParagraphStyle('AppH', fontName='Helvetica-Bold', fontSize=12, alignment=1)))
    story.append(Spacer(1, 6))
    story.append(t_contrib)

    doc.build(story, canvasmaker=VTUReportCanvas)
    print(f"Official VTU Format Report PDF built successfully: {output_path}")

if __name__ == "__main__":
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_file = os.path.join(out_dir, "Agentic_Enterprise_AI_Assistant_VTU_Final_Report.pdf")
    build_pdf(out_file)
