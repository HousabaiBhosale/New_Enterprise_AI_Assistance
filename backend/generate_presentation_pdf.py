import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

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
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor("#64748b"))
        
        # Header (pages after title)
        if self._pageNumber > 1:
            self.drawString(40, 580, "ResolveX — Autonomous Multi-Agent Enterprise AI Assistant | PPT Presentation Content")
            self.setStrokeColor(colors.HexColor("#e2e8f0"))
            self.setLineWidth(0.75)
            self.line(40, 574, 752, 574)
        
        # Footer
        self.setFont("Helvetica", 8)
        self.drawString(40, 25, "Confidential — Department of AI & ML Course Project (22UAI706P)")
        page_str = f"Slide {self._pageNumber} of {page_count}"
        self.drawRightString(752, 25, page_str)
        self.setStrokeColor(colors.HexColor("#e2e8f0"))
        self.setLineWidth(0.75)
        self.line(40, 35, 752, 35)
        self.restoreState()

def build_presentation_pdf(output_path):
    # Landscape Letter: 792 x 612
    doc = SimpleDocTemplate(
        output_path,
        pagesize=landscape(letter),
        leftMargin=40,
        rightMargin=40,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    # Custom styles
    slide_title_style = ParagraphStyle(
        'SlideTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#0f172a"),
        spaceAfter=4
    )

    slide_subtitle_style = ParagraphStyle(
        'SlideSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#6366f1"),
        spaceAfter=12
    )

    card_header_style = ParagraphStyle(
        'CardHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#1e293b")
    )

    body_style = ParagraphStyle(
        'CardBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#334155")
    )

    bullet_style = ParagraphStyle(
        'CardBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor("#1e293b"),
        leftIndent=10
    )

    notes_style = ParagraphStyle(
        'SpeakerNotes',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#475569")
    )

    story = []

    def make_slide_header(slide_num, title, subtitle):
        return [
            Paragraph(f"<b>SLIDE {slide_num}: {title.upper()}</b>", slide_title_style),
            Paragraph(subtitle, slide_subtitle_style),
            HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#6366f1"), spaceAfter=10)
        ]

    def make_two_column_table(left_content, right_content, col_widths=[350, 350]):
        t = Table([[left_content, right_content]], colWidths=col_widths)
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ]))
        return t

    def make_box(title, items, border_color="#e2e8f0", bg_color="#f8fafc", width=340):
        flowables = [
            Paragraph(f"<b>{title}</b>", card_header_style),
            Spacer(1, 4)
        ]
        for it in items:
            flowables.append(Paragraph(f"• {it}", bullet_style))
            flowables.append(Spacer(1, 2))
        
        t = Table([[flowables]], colWidths=[width])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor(bg_color)),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor(border_color)),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ]))
        return t

    def make_notes_box(notes_text, width=705):
        content = [
            Paragraph("<b>🎙️ Presenter / Speaker Notes:</b>", card_header_style),
            Spacer(1, 2),
            Paragraph(notes_text, notes_style)
        ]
        t = Table([[content]], colWidths=[width])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f1f5f9")),
            ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor("#cbd5e1")),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ]))
        return t

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide
    # -------------------------------------------------------------
    title_box = [
        Spacer(1, 40),
        Paragraph("<font color='#6366f1'><b>AUTONOMOUS MULTI-AGENT ARCHITECTURE</b></font>", ParagraphStyle('Sub', fontName='Helvetica-Bold', fontSize=12, leading=16, alignment=1)),
        Spacer(1, 10),
        Paragraph("<b>ResolveX: Agentic Enterprise AI Assistant</b>", ParagraphStyle('Title', fontName='Helvetica-Bold', fontSize=26, leading=32, textColor=colors.HexColor("#0f172a"), alignment=1)),
        Spacer(1, 8),
        Paragraph("A Unified Conversational Multi-Agent Platform with RAG, RBAC, and Human-in-the-Loop Governance", ParagraphStyle('Sub2', fontName='Helvetica', fontSize=12, leading=16, textColor=colors.HexColor("#475569"), alignment=1)),
        Spacer(1, 20),
        HRFlowable(width="60%", thickness=2, color=colors.HexColor("#6366f1"), spaceAfter=20),
        Paragraph("<b>Department of Artificial Intelligence & Machine Learning</b><br/>Basaveshwar Engineering College, Bagalkot<br/>Course Project Work (22UAI706P)", ParagraphStyle('Affil', fontName='Helvetica', fontSize=10, leading=14, textColor=colors.HexColor("#334155"), alignment=1)),
        Spacer(1, 30),
        make_notes_box("Welcome the audience. Introduce ResolveX as an enterprise solution addressing the fragmentation of corporate software by unifying HR, Sales, and Support under an autonomous LangGraph multi-agent network.")
    ]
    story.extend(title_box)
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 2: Problem Statement & Motivation
    # -------------------------------------------------------------
    story.extend(make_slide_header(2, "Problem Statement & Industry Motivation", "Why traditional enterprise software and simple chatbots fail in corporate environments"))
    
    b1 = make_box("1. The Enterprise Silo Dilemma", [
        "Employees juggle 4-6 disconnected portals (BambooHR, Jira, Salesforce, SharePoint).",
        "Routine questions ('How many leaves do I have left?') waste hours of HR manager time.",
        "Sales reps manually calculate revenue and sift through complex pricing playbooks.",
        "Customer support faces SLA breaches due to manual triage and search in static PDFs."
    ], border_color="#f87171", bg_color="#fef2f2")

    b2 = make_box("2. The Failure of Generic LLMs & Chatbots", [
        "<b>Hallucination Risk:</b> Standard LLMs guess numbers instead of querying live SQL databases.",
        "<b>No Safety Boundaries:</b> AI could grant 30-day leaves or huge discounts autonomously.",
        "<b>No Departmental Security:</b> Lack of Role-Based Access Control (RBAC) allows leaks.",
        "<b>Zero Governance:</b> No tamper-evident audit logs of which tool the AI invoked."
    ], border_color="#fbbf24", bg_color="#fffbeb")

    story.append(make_two_column_table(b1, b2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Explain that modern companies suffer from fragmented systems. Emphasize that while ChatGPT is popular, enterprises cannot use raw LLMs because they hallucinate, lack database connectivity, and cannot be trusted with unsupervised financial or personnel actions."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 3: Proposed Solution — ResolveX
    # -------------------------------------------------------------
    story.extend(make_slide_header(3, "The Solution: ResolveX Enterprise Platform", "An intelligent, governed multi-agent architecture uniting enterprise data"))

    b3 = make_box("Key Architectural Pillars", [
        "<b>Single Conversational Front-Door:</b> One natural language chat for all departments.",
        "<b>LangGraph Multi-Agent Routing:</b> Intelligent Supervisor routes queries to specialists.",
        "<b>Hybrid Relational & Vector Storage:</b> SQL for exact figures; Qdrant RAG for policies.",
        "<b>Human-in-the-Loop (HITL) Gate:</b> Auto-executes small tasks; pauses high-risk actions.",
        "<b>Enterprise RBAC Matrix:</b> Restricts cross-departmental queries at the supervisor level.",
        "<b>Automated Artifact Generation:</b> Compiles branded PDF audits and Excel tables live."
    ], border_color="#818cf8", bg_color="#eef2ff")

    b4 = make_box("Target Beneficiaries", [
        "<b>Employees:</b> Apply for leave, inspect balances, and check policies in 10 seconds.",
        "<b>HR Managers:</b> Auto-approves routine requests; one-click approval for extended leaves.",
        "<b>Sales Directors:</b> Instant revenue analytics, deal pricing, and customer history.",
        "<b>Support Leads:</b> Automated incident classification, SLA countdowns, and SOP search.",
        "<b>Executive Leadership:</b> Real-time operational visibility and full compliance auditing."
    ], border_color="#34d399", bg_color="#ecfdf5")

    story.append(make_two_column_table(b3, b4))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Highlight that ResolveX combines three revolutionary technologies: LangGraph for multi-agent choreography, Qdrant for semantic policy RAG, and Human-in-the-Loop review for guaranteed safety."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 4: High-Level System Architecture
    # -------------------------------------------------------------
    story.extend(make_slide_header(4, "High-Level System Architecture", "Data flow from user interaction to agent reasoning and database execution"))

    b_arch1 = make_box("Frontend & API Gateway", [
        "<b>React 19 SPA:</b> Ultra-fast client built with Vite 8, Tailwind CSS, and Chart.js.",
        "<b>FastAPI Gateway:</b> High-throughput async REST endpoints and WebSockets (/ws/chat).",
        "<b>Stateless JWT Auth:</b> Role-based token claims (Admin, HR, Sales, Support, Employee).",
        "<b>Workflow Streaming:</b> Live WebSocket feeds showing agent thoughts in real-time."
    ], border_color="#93c5fd", bg_color="#eff6ff")

    b_arch2 = make_box("Execution & Governance Layer", [
        "<b>Supervisor Agent:</b> Analyzes intent, checks RBAC permissions, routes to agent node.",
        "<b>Domain ReAct Agents:</b> HR Agent, Sales Agent, Support Agent with custom tools.",
        "<b>Relational Data:</b> PostgreSQL / SQLite fallback for ACID-compliant transactions.",
        "<b>Vector RAG:</b> Qdrant Vector DB with FastEmbed (384-dim dense semantic search).",
        "<b>HITL Queue:</b> Intercepts high-stakes proposals for human manager review."
    ], border_color="#c084fc", bg_color="#faf5ff")

    story.append(make_two_column_table(b_arch1, b_arch2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Walk the audience through the flow: A user types a request in React -> sent to FastAPI -> Supervisor evaluates permissions -> routes to HR, Sales, or Support -> Agent calls SQL or Qdrant -> if risk threshold is exceeded, sent to HITL queue -> response returned."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 5: The Specialized Agents in Detail
    # -------------------------------------------------------------
    story.extend(make_slide_header(5, "The Multi-Agent Roster & Capabilities", "Detailed breakdown of the 4 autonomous agents and their specialized toolsets"))

    b_ag1 = make_box("1. Supervisor & HR Agents", [
        "<b>Supervisor Agent:</b> Built with LangGraph StateGraph. Manages routing, conversational continuity, and enforces strict RBAC boundaries.",
        "<b>HR Sentinel Agent:</b>",
        "  • <i>check_leave_balance:</i> Reads live Employee table.",
        "  • <i>apply_leave_request:</i> Deducts days; triggers HITL if > 3 days.",
        "  • <i>get_leave_history:</i> Retrieves past leave applications.",
        "  • <i>query_hr_policy:</i> Qdrant semantic search on hr_policy.md.",
        "  • <i>generate_employee_leave_report:</i> Creates styled PDF report."
    ], border_color="#818cf8", bg_color="#eef2ff")

    b_ag2 = make_box("2. Sales & Support Agents", [
        "<b>Sales Commercial Copilot:</b>",
        "  • <i>get_sales_revenue:</i> Real-time sum of completed orders ($26,550).",
        "  • <i>get_customer_orders:</i> Customer transaction histories.",
        "  • <i>create_sales_order:</i> Places order; triggers HITL if > $1,000.",
        "  • <i>query_sales_playbook:</i> Volume discount & pricing RAG search.",
        "<b>Customer Support Sentinel:</b>",
        "  • <i>get_ticket_status & get_customer_tickets:</i> Helpdesk incident lookup.",
        "  • <i>create_support_ticket & escalate_ticket_to_human:</i> HITL escalation.",
        "  • <i>query_support_sop:</i> Search 30-day refund rules & SLA matrix."
    ], border_color="#34d399", bg_color="#ecfdf5")

    story.append(make_two_column_table(b_ag1, b_ag2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Point out that each agent is a specialist equipped with dedicated Python tools. They do not guess or fabricate information; they invoke real functions connected to the database."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 6: Dual Database & RAG Architecture
    # -------------------------------------------------------------
    story.extend(make_slide_header(6, "Dual Database & Semantic RAG Storage", "Resilient hybrid data architecture for structured records and unstructured documents"))

    b_db1 = make_box("Relational Database: Dual Architecture", [
        "<b>PostgreSQL (Production):</b> Enterprise SQL engine handling concurrent multi-user ACID transactions and sequence synchronization.",
        "<b>SQLite Fallback (enterprise.db):</b> Zero-config embedded database automatically activated if PostgreSQL is unreachable.",
        "<b>SQLAlchemy ORM 2.0:</b> Unified data layer allowing the application to run seamlessly across both engines without changing a single query.",
        "<b>Tables:</b> users, employees, leave_requests, products, orders, support_tickets, approval_requests, audit_logs."
    ], border_color="#38bdf8", bg_color="#f0f9ff")

    b_db2 = make_box("Vector Database: Semantic RAG", [
        "<b>Qdrant Vector Database:</b> Stores dense vector embeddings of company documentation with metadata filtering by department.",
        "<b>FastEmbed (bge-small-en-v1.5):</b> High-speed neural model generating 384-dimensional dense vectors.",
        "<b>Deterministic Hash Fallback:</b> Normalized projection vectorizer ensuring zero downtime even if neural libraries are offline.",
        "<b>Indexed Docs:</b> hr_policy.md, sales_playbook.md, support_sop.md, engineering_security_access.md."
    ], border_color="#a855f7", bg_color="#faf5ff")

    story.append(make_two_column_table(b_db1, b_db2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Explain the beauty of this design: Relational SQL stores exact numbers (revenue, leave days), while Qdrant stores document meaning. The dual PostgreSQL/SQLite fallback guarantees the project runs on any laptop out of the box with zero installation errors."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 7: Safety, Governance & HITL
    # -------------------------------------------------------------
    story.extend(make_slide_header(7, "Enterprise Safety: HITL & RBAC", "How ResolveX prevents hallucinations, financial fraud, and unauthorized data leaks"))

    b_gov1 = make_box("Human-in-the-Loop (HITL) Triggers", [
        "<b>Extended Leave Gating:</b> Leave requests > 3 days are held in status 'Pending Approval' until an HR manager signs off.",
        "<b>High-Value Order Protection:</b> Sales orders > $1,000 halt for Sales Director authorization before charging.",
        "<b>Support SLA Escalation:</b> Critical/disputed tickets escalate to the supervisor triage queue.",
        "<b>Approval Hub:</b> Managers review proposals with impact values ($24,000 or 5 days) and agent confidence scores (94%)."
    ], border_color="#f97316", bg_color="#fff7ed")

    b_gov2 = make_box("Security & Compliance Controls", [
        "<b>RBAC Security Gate:</b> Enforced by the Supervisor. Employees cannot access sales revenue; sales reps cannot approve leaves.",
        "<b>Bcrypt Password Hashing:</b> Salted, one-way cryptographic encryption for all enterprise user accounts.",
        "<b>Tamper-Evident Audit Ledger:</b> Permanent audit table logging user IDs, prompts, tool decisions, timestamps, and execution statuses.",
        "<b>Legal & Compliance Ready:</b> Aligns with corporate SOC2, ISO 27001, and GDPR soft-deletion standards."
    ], border_color="#10b981", bg_color="#f0fdf4")

    story.append(make_two_column_table(b_gov1, b_gov2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Stress that enterprises cannot adopt AI without safety rails. HITL ensures the AI assists humans rather than replacing them on critical decisions."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 8: Technology Stack Summary
    # -------------------------------------------------------------
    story.extend(make_slide_header(8, "Complete Technology Stack", "Modern, production-grade frameworks across all architectural tiers"))

    t_stack = Table([
        [Paragraph("<b>Layer</b>", card_header_style), Paragraph("<b>Technologies Used</b>", card_header_style), Paragraph("<b>Key Purpose & Justification</b>", card_header_style)],
        [Paragraph("<b>Frontend</b>", body_style), Paragraph("React 19, Vite 8, React Router 7, Chart.js, Framer Motion", body_style), Paragraph("Concurrent UI rendering, sub-second HMR builds, and dynamic interactive charts.", body_style)],
        [Paragraph("<b>Backend API</b>", body_style), Paragraph("FastAPI 0.111, Uvicorn 0.29, Pydantic v2, WebSockets", body_style), Paragraph("Asynchronous high throughput, automatic OpenAPI docs, and real-time step streaming.", body_style)],
        [Paragraph("<b>AI & Agents</b>", body_style), Paragraph("LangGraph 0.0.60, LangChain Core 0.2, ChatGroq, Qwen 3.8-27B", body_style), Paragraph("Stateful cyclical multi-agent graph with sub-second LPU inference cloud.", body_style)],
        [Paragraph("<b>Databases</b>", body_style), Paragraph("PostgreSQL (Production), SQLite (Fallback), Qdrant Vector DB", body_style), Paragraph("ACID relational transactions + semantic dense vector RAG search.", body_style)],
        [Paragraph("<b>Embeddings</b>", body_style), Paragraph("FastEmbed (BAAI/bge-small-en-v1.5) + Hash Fallback", body_style), Paragraph("Local 384-dimensional dense semantic embeddings without GPU requirements.", body_style)],
        [Paragraph("<b>Reporting</b>", body_style), Paragraph("ReportLab 4.2 (PDF), Pandas 2.2, OpenPyXL 3.1 (Excel)", body_style), Paragraph("Programmatic generation of executive PDF statements and Excel data tables.", body_style)],
    ], colWidths=[110, 260, 335])
    t_stack.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_stack)
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Emphasize the state-of-the-art tech choices: React 19, FastAPI, LangGraph, and Groq-powered Qwen 3.8. Every component is production-ready."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 9: Frontend Dashboards Walkthrough
    # -------------------------------------------------------------
    story.extend(make_slide_header(9, "Frontend Dashboards & Interfaces", "A tour of the specialized interfaces available in the ResolveX web application"))

    b_dash1 = make_box("Executive & Chat Studios", [
        "<b>Overview Dashboard (/):</b> KPI metric tiles for Revenue ($26,550), Open Tickets (5), Pending Approvals (3), and 30-day activity trends.",
        "<b>Interactive Chat Studio (/chat):</b> Real-time conversational interface with live execution traces (Supervisor -> Agent -> Tool -> Synthesis).",
        "<b>Approvals Hub (/approvals):</b> Dedicated authorization desk for managers to approve or reject flagged agent proposals.",
        "<b>Documents Hub (/documents):</b> Drag-and-drop document upload, chunk inspection, and semantic search testing sandbox."
    ], border_color="#6366f1", bg_color="#eef2ff")

    b_dash2 = make_box("Specialized Department Portals", [
        "<b>HR Sentinel Hub (/hr):</b> Active headcount, pending leave counters, recent hires table, and inline policy query copilot.",
        "<b>Sales & Revenue Hub (/sales):</b> Live gross revenue charts, top product breakdowns, deal win rate, and sales copilot.",
        "<b>Support Helpdesk Hub (/support):</b> SLA countdowns, priority breakdown (Critical, High, Medium, Low), and ticket queues.",
        "<b>Executive Reports Hub (/reports):</b> On-demand instant download of PDF audits and Excel operational statements."
    ], border_color="#10b981", bg_color="#ecfdf5")

    story.append(make_two_column_table(b_dash1, b_dash2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Show that ResolveX is not just a chat window. It is a full enterprise ERP/portal suite with dedicated department dashboards for HR, Sales, Support, and Administration."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 10: Live Workflow Demonstrations
    # -------------------------------------------------------------
    story.extend(make_slide_header(10, "Live Workflows & Validation Case Studies", "Real-world demonstrations showing multi-agent reasoning, database execution, and HITL"))

    b_demo1 = make_box("Case Study 1: Leave Application & Report", [
        "<b>Prompt:</b> 'Apply leave for 2 days for vacation' -> asks for Employee ID.",
        "<b>Execution:</b> User gives ID #2 -> Auto-approves leave (Request #17) -> Balance decrements from 10 to 8 days.",
        "<b>Extended Leave:</b> User asks for 5 days -> Flags duration > 3 -> Halts and routes to Approval #5 for manager sign-off.",
        "<b>Report Export:</b> 'Generate report for this' -> Instantly compiles official PDF with direct download link."
    ], border_color="#818cf8", bg_color="#eef2ff")

    b_demo2 = make_box("Case Study 2: Sales Revenue & High-Value Order", [
        "<b>Prompt:</b> 'What is our total completed sales revenue?'",
        "<b>Execution:</b> Invokes get_sales_revenue() -> Aggregates orders table -> Returns exact math: $26,550 across 26 orders (Avg: $1,021.15).",
        "<b>Order Placement:</b> Order 2x Enterprise AI Suite ($2,400) -> Exceeds $1,000 threshold -> Routes to Sales Director queue (Approval #6).",
        "<b>RBAC Test:</b> Employee asks for revenue -> Supervisor immediately blocks query with Access Restricted notice."
    ], border_color="#34d399", bg_color="#ecfdf5")

    story.append(make_two_column_table(b_demo1, b_demo2))
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Demonstrate the actual live execution of the project. Mention that every query was tested live against the running application and database."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 11: Competitive Advantage vs Existing Solutions
    # -------------------------------------------------------------
    story.extend(make_slide_header(11, "Competitive Analysis & Value Proposition", "How ResolveX compares to traditional software and raw LLM chatbots"))

    t_comp = Table([
        [Paragraph("<b>Evaluation Dimension</b>", card_header_style), Paragraph("<b>Standard ChatGPT / LLM</b>", card_header_style), Paragraph("<b>Traditional ERP (SAP/Workday)</b>", card_header_style), Paragraph("<b>ResolveX Multi-Agent</b>", card_header_style)],
        [Paragraph("<b>Interaction Model</b>", body_style), Paragraph("Natural language only; no DB actions", body_style), Paragraph("Complex, rigid web forms", body_style), Paragraph("Natural language chat + direct DB actions", body_style)],
        [Paragraph("<b>Accuracy on Numbers</b>", body_style), Paragraph("Prone to hallucinations & guessing", body_style), Paragraph("Exact SQL calculations", body_style), Paragraph("Exact live SQL math via tool invocation", body_style)],
        [Paragraph("<b>Safety & Risk Control</b>", body_style), Paragraph("Unsupervised; risky for finance/HR", body_style), Paragraph("Manual approvals for everything", body_style), Paragraph("Balanced Human-in-the-Loop thresholds", body_style)],
        [Paragraph("<b>Document Retrieval</b>", body_style), Paragraph("Static training cut-off; misses policies", body_style), Paragraph("Requires manual PDF reading", body_style), Paragraph("Semantic RAG via Qdrant Vector Store", body_style)],
        [Paragraph("<b>Security & Privacy</b>", body_style), Paragraph("One-size-fits-all prompt; leaks data", body_style), Paragraph("Complex, cumbersome permissions", body_style), Paragraph("Embedded Supervisor RBAC Security Gates", body_style)],
    ], colWidths=[120, 190, 190, 205])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#f1f5f9")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BACKGROUND', (3,1), (3,-1), colors.HexColor("#ecfdf5")),
    ]))
    story.append(t_comp)
    story.append(Spacer(1, 10))
    story.append(make_notes_box("Summarize why ResolveX is the best of both worlds: it has the natural conversational power of ChatGPT combined with the strict accuracy, safety, and security of enterprise ERPs."))
    story.append(PageBreak())

    # -------------------------------------------------------------
    # SLIDE 12: Conclusion & Future Roadmap
    # -------------------------------------------------------------
    story.extend(make_slide_header(12, "Conclusion & Future Roadmap", "Project achievements, key takeaways, and future expansion possibilities"))

    b_conc = make_box("Key Project Takeaways", [
        "<b>Fully Functional Platform:</b> Successfully unified HR, Sales, and Support under an autonomous LangGraph supervisor.",
        "<b>Zero-Hallucination Architecture:</b> Exact operational math via SQL tools; grounded policy answers via Qdrant RAG.",
        "<b>Safety First:</b> Demonstrated effective Human-in-the-Loop approval gates on extended leaves and large financial deals.",
        "<b>Developer & Production Ready:</b> Runs seamlessly locally via SQLite and scales to cloud PostgreSQL via Docker."
    ], border_color="#3b82f6", bg_color="#eff6ff")

    b_future = make_box("Future Research & Roadmap", [
        "<b>Voice-Activated Copilot:</b> Bi-directional voice streaming via WebSockets and Whisper speech-to-text.",
        "<b>External ERP Connectors:</b> Direct sync with live Salesforce, SAP, and BambooHR REST APIs.",
        "<b>Multi-Modal Ingestion:</b> Image and scanned invoice parsing using Gemini Vision API.",
        "<b>Predictive Analytics:</b> Proactive workforce burnout detection and churn risk modeling."
    ], border_color="#a855f7", bg_color="#faf5ff")

    story.append(make_two_column_table(b_conc, b_future))
    story.append(Spacer(1, 15))
    story.append(Paragraph("<font color='#059669'><b>Thank You! Questions & Answers Session</b></font>", ParagraphStyle('QnA', fontName='Helvetica-Bold', fontSize=14, leading=18, alignment=1)))
    story.append(Spacer(1, 5))
    story.append(make_notes_box("Conclude the presentation. Thank the evaluators/audience and open the floor for questions on architecture, LangGraph state machine, RAG implementation, or security."))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Presentation PDF successfully built at: {output_path}")

if __name__ == "__main__":
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_file = os.path.join(out_dir, "ResolveX_Project_Presentation_Guide.pdf")
    build_presentation_pdf(out_file)
