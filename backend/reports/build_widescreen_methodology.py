import os
import subprocess
import shutil

def create_widescreen_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <filter id="cardShadow" x="-3%" y="-5%" width="106%" height="112%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
    <linearGradient id="bannerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020617"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
    <marker id="arrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f172a" />
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#15803d" />
    </marker>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#b91c1c" />
    </marker>
  </defs>

  <!-- ============================================================== -->
  <!-- 1. TOP HEADER BANNER (WIDESCREEN 16:9)                         -->
  <!-- ============================================================== -->
  <g transform="translate(160, 20)" filter="url(#cardShadow)">
    <rect width="1600" height="85" rx="42" fill="url(#bannerGrad)" stroke="#38bdf8" stroke-width="3"/>
    <text x="800" y="42" fill="#ffffff" font-size="28" font-weight="900" font-family="Georgia, serif" text-anchor="middle" letter-spacing="1">PROPOSED METHODOLOGY: WORKFLOW PIPELINE</text>
    <text x="800" y="70" fill="#38bdf8" font-size="18" font-weight="800" text-anchor="middle">ResolveX – End-to-End Execution Flow: Ingestion → Gateway → Routing → Reasoning → HITL → Output</text>
  </g>

  <!-- ============================================================== -->
  <!-- 2. COLUMN 1: DATA & KNOWLEDGE INGESTION (x: 40 to 380)        -->
  <!-- ============================================================== -->
  <g transform="translate(40, 125)" filter="url(#cardShadow)">
    <rect width="340" height="915" rx="16" fill="#f5f3ff" stroke="#7e22ce" stroke-width="3.5"/>
    <rect x="18" y="16" width="44" height="44" rx="10" fill="#7e22ce"/>
    <text x="40" y="46" fill="#ffffff" font-size="22" text-anchor="middle">📁</text>
    <text x="72" y="36" fill="#3b0764" font-size="19" font-weight="900">1. Data Foundations</text>
    <text x="72" y="54" fill="#0f172a" font-size="12" font-weight="700">Dual Persistence Subsystem</text>

    <!-- Sub-Box 1: Enterprise Documents -->
    <g transform="translate(15, 75)">
      <rect width="310" height="235" rx="12" fill="#ffffff" stroke="#9333ea" stroke-width="2"/>
      <text x="15" y="26" fill="#581c87" font-size="15" font-weight="900">📄 4 Enterprise Documents</text>
      <!-- Badges -->
      <g transform="translate(15, 38)">
        <rect width="130" height="32" rx="6" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.5"/>
        <text x="65" y="21" fill="#581c87" font-size="12" font-weight="800" text-anchor="middle">hr_policy.md</text>
      </g>
      <g transform="translate(155, 38)">
        <rect width="140" height="32" rx="6" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.5"/>
        <text x="70" y="21" fill="#581c87" font-size="12" font-weight="800" text-anchor="middle">sales_playbook.md</text>
      </g>
      <g transform="translate(15, 78)">
        <rect width="130" height="32" rx="6" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.5"/>
        <text x="65" y="21" fill="#581c87" font-size="12" font-weight="800" text-anchor="middle">support_sop.md</text>
      </g>
      <g transform="translate(155, 78)">
        <rect width="140" height="32" rx="6" fill="#f3e8ff" stroke="#a855f7" stroke-width="1.5"/>
        <text x="70" y="21" fill="#581c87" font-size="12" font-weight="800" text-anchor="middle">security.md</text>
      </g>
      <line x1="20" y1="125" x2="290" y2="125" stroke="#e2e8f0" stroke-width="1.5"/>
      <text x="15" y="148" fill="#0f172a" font-size="13" font-weight="800">• Recursive Chunking: 500c / 50o</text>
      <text x="15" y="172" fill="#0f172a" font-size="13" font-weight="800">• FastEmbed (BGE-Small, 384-dim)</text>
      <text x="15" y="196" fill="#065f46" font-size="13" font-weight="900">→ Qdrant Vector Database</text>
      <text x="15" y="218" fill="#475569" font-size="12" font-weight="700">Collection: 'enterprise_docs'</text>
    </g>

    <!-- Sub-Box 2: Relational DB -->
    <g transform="translate(15, 330)">
      <rect width="310" height="555" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
      <text x="15" y="30" fill="#9a3412" font-size="16" font-weight="900">🗄️ Relational Database (SQL)</text>
      <text x="15" y="52" fill="#c2410c" font-size="13" font-weight="800">PostgreSQL (Prod) / SQLite (Dev)</text>
      <text x="15" y="72" fill="#475569" font-size="12" font-weight="700">Engine: SQLAlchemy 2.0 ORM</text>

      <!-- Tables inside -->
      <g transform="translate(15, 90)">
        <rect width="280" height="48" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
        <text x="15" y="24" fill="#9a3412" font-size="14" font-weight="900">👥 employees</text>
        <text x="15" y="40" fill="#475569" font-size="11">8 records (Name, Role, Dept, Balance)</text>
      </g>
      <g transform="translate(15, 148)">
        <rect width="280" height="48" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
        <text x="15" y="24" fill="#9a3412" font-size="14" font-weight="900">🌴 leave_requests</text>
        <text x="15" y="40" fill="#475569" font-size="11">ID, employee_id, days, status</text>
      </g>
      <g transform="translate(15, 206)">
        <rect width="280" height="48" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
        <text x="15" y="24" fill="#9a3412" font-size="14" font-weight="900">📦 orders &amp; products</text>
        <text x="15" y="40" fill="#475569" font-size="11">26 orders ($26,550 rev, catalog)</text>
      </g>
      <g transform="translate(15, 264)">
        <rect width="280" height="48" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
        <text x="15" y="24" fill="#9a3412" font-size="14" font-weight="900">🎫 support_tickets</text>
        <text x="15" y="40" fill="#475569" font-size="11">14 tickets (priority, status, notes)</text>
      </g>
      <g transform="translate(15, 322)">
        <rect width="280" height="48" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
        <text x="15" y="24" fill="#9a3412" font-size="14" font-weight="900">🛑 approvals (HITL)</text>
        <text x="15" y="40" fill="#475569" font-size="11">Pending review queue for managers</text>
      </g>
      <g transform="translate(15, 380)">
        <rect width="280" height="48" rx="6" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
        <text x="15" y="24" fill="#9a3412" font-size="14" font-weight="900">📝 audit_logs</text>
        <text x="15" y="40" fill="#475569" font-size="11">Tamper-evident operational trail</text>
      </g>

      <rect x="15" y="445" width="280" height="85" rx="8" fill="#ffffff" stroke="#ea580c" stroke-width="1.5"/>
      <text x="25" y="25" fill="#7c2d12" font-size="13" font-weight="900">Zero-Hallucination SQL Core:</text>
      <text x="25" y="45" fill="#0f172a" font-size="12" font-weight="700">• Real-time ORM queries</text>
      <text x="25" y="65" fill="#0f172a" font-size="12" font-weight="700">• Live revenue aggregations</text>
    </g>
  </g>

  <!-- Arrow Col 1 -> Col 2 -->
  <line x1="380" y1="520" x2="420" y2="520" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>

  <!-- ============================================================== -->
  <!-- 3. COLUMN 2: CLIENT UI & GATEWAY (x: 420 to 760)               -->
  <!-- ============================================================== -->
  <g transform="translate(420, 125)" filter="url(#cardShadow)">
    <rect width="340" height="915" rx="16" fill="#e0f2fe" stroke="#0284c7" stroke-width="3.5"/>
    <rect x="18" y="16" width="44" height="44" rx="10" fill="#0284c7"/>
    <text x="40" y="46" fill="#ffffff" font-size="22" text-anchor="middle">🔒</text>
    <text x="72" y="36" fill="#0c4a6e" font-size="19" font-weight="900">2. Client &amp; Gateway</text>
    <text x="72" y="54" fill="#0f172a" font-size="12" font-weight="700">Authentication &amp; RBAC Gate</text>

    <!-- Client Box -->
    <g transform="translate(15, 75)">
      <rect width="310" height="240" rx="12" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="15" y="28" fill="#0369a1" font-size="16" font-weight="900">💻 React 19 Frontend (Vite)</text>
      <text x="15" y="50" fill="#0f172a" font-size="13" font-weight="700">• Natural-Language Chat Interface</text>
      <text x="15" y="72" fill="#0f172a" font-size="13" font-weight="700">• Real-Time Workflow Stepper</text>
      <text x="15" y="94" fill="#0f172a" font-size="13" font-weight="700">• Approvals Hub for Managers</text>
      <text x="15" y="116" fill="#0f172a" font-size="13" font-weight="700">• Departmental Dashboards</text>
      <rect x="15" y="135" width="280" height="85" rx="8" fill="#f0f9ff" stroke="#38bdf8" stroke-width="1.5"/>
      <text x="25" y="25" fill="#0369a1" font-size="13" font-weight="900">User Query Input Example:</text>
      <text x="25" y="48" fill="#0f172a" font-size="12" font-weight="800">"Total completed sales revenue?"</text>
      <text x="25" y="68" fill="#0f172a" font-size="12" font-weight="800">"Apply leave for 2 days, sick"</text>
    </g>

    <!-- Gateway Box -->
    <g transform="translate(15, 335)">
      <rect width="310" height="550" rx="12" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="15" y="30" fill="#0369a1" font-size="16" font-weight="900">🛡️ FastAPI Gateway &amp; Auth</text>
      <text x="15" y="52" fill="#0f172a" font-size="13" font-weight="700">• JWT Bearer Authentication</text>
      <text x="15" y="72" fill="#0f172a" font-size="13" font-weight="700">• WebSocket /ws/chat Manager</text>

      <text x="15" y="105" fill="#0c4a6e" font-size="14" font-weight="900">RBAC Permissions Matrix:</text>
      <g transform="translate(15, 120)">
        <rect width="280" height="42" rx="6" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/>
        <text x="12" y="26" fill="#1e3a8a" font-size="13" font-weight="900">ADMIN: Full System Access</text>
      </g>
      <g transform="translate(15, 172)">
        <rect width="280" height="42" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>
        <text x="12" y="26" fill="#064e3b" font-size="13" font-weight="900">HR: Leaves, Records &amp; Policy</text>
      </g>
      <g transform="translate(15, 224)">
        <rect width="280" height="42" rx="6" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>
        <text x="12" y="26" fill="#0369a1" font-size="13" font-weight="900">SALES: Revenue, Deals &amp; Orders</text>
      </g>
      <g transform="translate(15, 276)">
        <rect width="280" height="42" rx="6" fill="#fce7f3" stroke="#be185d" stroke-width="1.5"/>
        <text x="12" y="26" fill="#831843" font-size="13" font-weight="900">SUPPORT: Tickets, Triage &amp; SOP</text>
      </g>
      <g transform="translate(15, 328)">
        <rect width="280" height="42" rx="6" fill="#f1f5f9" stroke="#475569" stroke-width="1.5"/>
        <text x="12" y="26" fill="#0f172a" font-size="13" font-weight="900">EMPLOYEE: Personal Queries</text>
      </g>

      <rect x="15" y="390" width="280" height="135" rx="8" fill="#fef2f2" stroke="#ef4444" stroke-width="1.5"/>
      <text x="25" y="26" fill="#991b1b" font-size="14" font-weight="900">Security Gate Enforcement:</text>
      <text x="25" y="50" fill="#0f172a" font-size="12" font-weight="700">• Role verified on EVERY request</text>
      <text x="25" y="72" fill="#0f172a" font-size="12" font-weight="700">• Unauthorized calls blocked instantly</text>
      <text x="25" y="94" fill="#0f172a" font-size="12" font-weight="700">• Violation logged into audit ledger</text>
      <text x="25" y="116" fill="#991b1b" font-size="12" font-weight="800">→ "Access Restricted: Role required"</text>
    </g>
  </g>

  <!-- Arrow Col 2 -> Col 3 -->
  <line x1="760" y1="520" x2="800" y2="520" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>

  <!-- ============================================================== -->
  <!-- 4. COLUMN 3: MULTI-AGENT ORCHESTRATION (x: 800 to 1160)        -->
  <!-- ============================================================== -->
  <g transform="translate(800, 125)" filter="url(#cardShadow)">
    <rect width="360" height="915" rx="16" fill="#ede9fe" stroke="#6d28d9" stroke-width="3.5"/>
    <rect x="18" y="16" width="44" height="44" rx="10" fill="#6d28d9"/>
    <text x="40" y="46" fill="#ffffff" font-size="22" text-anchor="middle">🤖</text>
    <text x="72" y="36" fill="#3b0764" font-size="19" font-weight="900">3. LangGraph Orchestration</text>
    <text x="72" y="54" fill="#0f172a" font-size="12" font-weight="700">Supervisor &amp; Domain Specialists</text>

    <!-- Supervisor Card -->
    <g transform="translate(15, 75)">
      <rect width="330" height="155" rx="12" fill="#ffffff" stroke="#7c3aed" stroke-width="2.5"/>
      <text x="15" y="28" fill="#5b21b6" font-size="16" font-weight="900">Supervisor Agent (coordinator.py)</text>
      <text x="15" y="50" fill="#0f172a" font-size="13" font-weight="700">• Evaluates prompt domain</text>
      <text x="15" y="70" fill="#0f172a" font-size="13" font-weight="700">• Verifies role token access</text>
      <text x="15" y="90" fill="#0f172a" font-size="13" font-weight="700">• Dispatches to active specialist node</text>
      <rect x="15" y="105" width="300" height="36" rx="6" fill="#f5f3ff" stroke="#a78bfa" stroke-width="1.5"/>
      <text x="150" y="23" fill="#6d28d9" font-size="13" font-weight="900" text-anchor="middle">Engine: LangGraph StateGraph</text>
    </g>

    <!-- 3 Domain Specialists -->
    <g transform="translate(15, 245)">
      <rect width="330" height="205" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
      <text x="15" y="28" fill="#064e3b" font-size="16" font-weight="900">👥 HR Specialist Node (ReAct)</text>
      <text x="15" y="50" fill="#0f172a" font-size="13" font-weight="800">Target: Leave &amp; Workforce Inquiries</text>
      <text x="15" y="72" fill="#0f172a" font-size="13" font-weight="700">• apply_leave_request(emp_id, days)</text>
      <text x="15" y="94" fill="#0f172a" font-size="13" font-weight="700">• check_leave_balance(emp_id)</text>
      <text x="15" y="116" fill="#0f172a" font-size="13" font-weight="700">• get_leave_history(emp_id)</text>
      <text x="15" y="138" fill="#0f172a" font-size="13" font-weight="700">• query_hr_policy(query) [RAG]</text>
      <rect x="15" y="152" width="300" height="38" rx="6" fill="#ffffff" stroke="#15803d" stroke-width="1.5"/>
      <text x="150" y="24" fill="#064e3b" font-size="12" font-weight="900" text-anchor="middle">Rule: Requests &gt; 3 days trigger HITL review</text>
    </g>

    <g transform="translate(15, 465)">
      <rect width="330" height="210" rx="12" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>
      <text x="15" y="28" fill="#1e3a8a" font-size="16" font-weight="900">📈 Sales Specialist Node (ReAct)</text>
      <text x="15" y="50" fill="#0f172a" font-size="13" font-weight="800">Target: Revenue, Deals &amp; Orders</text>
      <text x="15" y="72" fill="#0f172a" font-size="13" font-weight="700">• create_sales_order(cust_id, prod_id)</text>
      <text x="15" y="94" fill="#0f172a" font-size="13" font-weight="700">• get_sales_revenue() [Live SQL Sum]</text>
      <text x="15" y="116" fill="#0f172a" font-size="13" font-weight="700">• get_customer_orders(cust_id)</text>
      <text x="15" y="138" fill="#0f172a" font-size="13" font-weight="700">• query_sales_playbook(query) [RAG]</text>
      <rect x="15" y="155" width="300" height="38" rx="6" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.5"/>
      <text x="150" y="24" fill="#1e3a8a" font-size="12" font-weight="900" text-anchor="middle">Rule: Orders &gt; $1,000 trigger HITL review</text>
    </g>

    <g transform="translate(15, 690)">
      <rect width="330" height="205" rx="12" fill="#fce7f3" stroke="#be185d" stroke-width="2.5"/>
      <text x="15" y="28" fill="#831843" font-size="16" font-weight="900">🎧 Support Specialist Node (ReAct)</text>
      <text x="15" y="50" fill="#0f172a" font-size="13" font-weight="800">Target: Customer Helpdesk &amp; Triage</text>
      <text x="15" y="72" fill="#0f172a" font-size="13" font-weight="700">• create_support_ticket(cust, issue)</text>
      <text x="15" y="94" fill="#0f172a" font-size="13" font-weight="700">• get_ticket_status(ticket_id)</text>
      <text x="15" y="116" fill="#0f172a" font-size="13" font-weight="700">• escalate_ticket_to_human(id, why)</text>
      <text x="15" y="138" fill="#0f172a" font-size="13" font-weight="700">• query_support_sop(query) [RAG]</text>
      <rect x="15" y="152" width="300" height="38" rx="6" fill="#ffffff" stroke="#be185d" stroke-width="1.5"/>
      <text x="150" y="24" fill="#831843" font-size="12" font-weight="900" text-anchor="middle">Automated Priority Triage &amp; Human Lead Queue</text>
    </g>
  </g>

  <!-- Arrow Col 3 -> Col 4 -->
  <line x1="1160" y1="520" x2="1200" y2="520" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>

  <!-- ============================================================== -->
  <!-- 5. COLUMN 4: REASONING & CONTROLLED TOOLS (x: 1200 to 1540)   -->
  <!-- ============================================================== -->
  <g transform="translate(1200, 125)" filter="url(#cardShadow)">
    <rect width="340" height="915" rx="16" fill="#fef08a" stroke="#ca8a04" stroke-width="3.5"/>
    <rect x="18" y="16" width="44" height="44" rx="10" fill="#a16207"/>
    <text x="40" y="46" fill="#ffffff" font-size="22" text-anchor="middle">🧠</text>
    <text x="72" y="36" fill="#713f12" font-size="19" font-weight="900">4. Reasoning &amp; Tools</text>
    <text x="72" y="54" fill="#0f172a" font-size="12" font-weight="700">Groq LLM &amp; Deterministic APIs</text>

    <!-- Groq Engine Box -->
    <g transform="translate(15, 75)">
      <rect width="310" height="215" rx="12" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="15" y="28" fill="#854d0e" font-size="16" font-weight="900">Groq LLM Reasoning Engine</text>
      <text x="15" y="50" fill="#0f172a" font-size="13" font-weight="800">• Qwen-2.5-32B / Llama-3-70B</text>
      <text x="15" y="72" fill="#0f172a" font-size="13" font-weight="700">• Sub-second latency inference</text>
      <text x="15" y="94" fill="#0f172a" font-size="13" font-weight="700">• ReAct Loop: Thought → Action → Observation</text>
      <rect x="15" y="115" width="280" height="85" rx="8" fill="#fefce8" stroke="#eab308" stroke-width="1.5"/>
      <text x="25" y="26" fill="#713f12" font-size="13" font-weight="900">Zero Hallucination Guarantee:</text>
      <text x="25" y="48" fill="#0f172a" font-size="12" font-weight="700">Figures fetched via SQL tools,</text>
      <text x="25" y="68" fill="#0f172a" font-size="12" font-weight="700">policies retrieved from Qdrant RAG</text>
    </g>

    <!-- Controlled Tools Box -->
    <g transform="translate(15, 305)">
      <rect width="310" height="580" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.5"/>
      <text x="15" y="30" fill="#064e3b" font-size="16" font-weight="900">🛠️ Controlled Enterprise Tools</text>
      <text x="15" y="50" fill="#475569" font-size="12" font-weight="700">Invoked via strictly validated JSON schemas</text>

      <g transform="translate(15, 70)">
        <rect width="280" height="85" rx="8" fill="#dcfce7" stroke="#16a34a" stroke-width="1.5"/>
        <text x="15" y="24" fill="#064e3b" font-size="14" font-weight="900">📄 Leave Application Tool</text>
        <text x="15" y="46" fill="#0f172a" font-size="12" font-weight="700">• Checks leave balance</text>
        <text x="15" y="66" fill="#0f172a" font-size="12" font-weight="700">• Generates formal leave record</text>
      </g>
      <g transform="translate(15, 165)">
        <rect width="280" height="85" rx="8" fill="#dbeafe" stroke="#2563eb" stroke-width="1.5"/>
        <text x="15" y="24" fill="#1e3a8a" font-size="14" font-weight="900">🛒 Order Placement Tool</text>
        <text x="15" y="46" fill="#0f172a" font-size="12" font-weight="700">• Validates product &amp; quantity</text>
        <text x="15" y="66" fill="#0f172a" font-size="12" font-weight="700">• Computes exact order total</text>
      </g>
      <g transform="translate(15, 260)">
        <rect width="280" height="85" rx="8" fill="#fce7f3" stroke="#db2777" stroke-width="1.5"/>
        <text x="15" y="24" fill="#831843" font-size="14" font-weight="900">🎫 Ticket Management Tool</text>
        <text x="15" y="46" fill="#0f172a" font-size="12" font-weight="700">• Auto-assigns tracking ID</text>
        <text x="15" y="66" fill="#0f172a" font-size="12" font-weight="700">• Scores issue urgency &amp; priority</text>
      </g>
      <g transform="translate(15, 355)">
        <rect width="280" height="85" rx="8" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.5"/>
        <text x="15" y="24" fill="#0369a1" font-size="14" font-weight="900">📊 SQL Analytics Tool</text>
        <text x="15" y="46" fill="#0f172a" font-size="12" font-weight="700">• Aggregates $26,550 revenue</text>
        <text x="15" y="66" fill="#0f172a" font-size="12" font-weight="700">• Computes avg deal size ($1,021)</text>
      </g>
      <g transform="translate(15, 450)">
        <rect width="280" height="110" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5"/>
        <text x="15" y="24" fill="#065f46" font-size="14" font-weight="900">📑 Report Generator Tool</text>
        <text x="15" y="46" fill="#0f172a" font-size="12" font-weight="700">• ReportLab PDF compilation</text>
        <text x="15" y="66" fill="#0f172a" font-size="12" font-weight="700">• OpenPyXL Excel generation</text>
        <text x="15" y="88" fill="#15803d" font-size="12" font-weight="800">→ Returns direct download URL</text>
      </g>
    </g>
  </g>

  <!-- Arrow Col 4 -> Col 5 -->
  <line x1="1540" y1="520" x2="1580" y2="520" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>

  <!-- ============================================================== -->
  <!-- 6. COLUMN 5: SAFETY (HITL) & ENTERPRISE OUTPUTS (1580 to 1880) -->
  <!-- ============================================================== -->
  <g transform="translate(1580, 125)" filter="url(#cardShadow)">
    <rect width="300" height="915" rx="16" fill="#ecfdf5" stroke="#059669" stroke-width="3.5"/>
    <rect x="18" y="16" width="44" height="44" rx="10" fill="#059669"/>
    <text x="40" y="46" fill="#ffffff" font-size="22" text-anchor="middle">🛡️</text>
    <text x="72" y="36" fill="#064e3b" font-size="19" font-weight="900">5. Safety &amp; Delivery</text>
    <text x="72" y="54" fill="#0f172a" font-size="12" font-weight="700">HITL Gate &amp; Multi-Channel Output</text>

    <!-- HITL Box -->
    <g transform="translate(15, 75)">
      <rect width="270" height="340" rx="12" fill="#ffe4e6" stroke="#e11d48" stroke-width="2.5"/>
      <text x="15" y="28" fill="#9f1239" font-size="15" font-weight="900">Human-in-the-Loop (HITL)</text>
      <text x="15" y="48" fill="#0f172a" font-size="12" font-weight="700">Deterministic Safety Gate</text>

      <!-- Split choices -->
      <g transform="translate(12, 65)">
        <rect width="246" height="65" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>
        <text x="12" y="22" fill="#064e3b" font-size="12" font-weight="900">✅ Auto-Authorized (Safe)</text>
        <text x="12" y="40" fill="#0f172a" font-size="11" font-weight="700">• Leave ≤ 3 Days</text>
        <text x="12" y="56" fill="#0f172a" font-size="11" font-weight="700">• Order ≤ $1,000 → Auto-Commit</text>
      </g>

      <g transform="translate(12, 140)">
        <rect width="246" height="110" rx="8" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>
        <text x="12" y="22" fill="#9a3412" font-size="12" font-weight="900">🛑 Approvals Hub (High-Risk)</text>
        <text x="12" y="40" fill="#0f172a" font-size="11" font-weight="700">• Leave &gt; 3 Days</text>
        <text x="12" y="56" fill="#0f172a" font-size="11" font-weight="700">• Order &gt; $1,000</text>
        <text x="12" y="74" fill="#0f172a" font-size="11" font-weight="700">• Ticket Escalations</text>
        <text x="12" y="96" fill="#c2410c" font-size="11" font-weight="900">Held as 'Pending' in DB</text>
      </g>

      <g transform="translate(12, 260)">
        <rect width="118" height="40" rx="6" fill="#15803d"/>
        <text x="59" y="25" fill="#ffffff" font-size="13" font-weight="900" text-anchor="middle">Approve</text>
      </g>
      <g transform="translate(140, 260)">
        <rect width="118" height="40" rx="6" fill="#dc2626"/>
        <text x="59" y="25" fill="#ffffff" font-size="13" font-weight="900" text-anchor="middle">Reject</text>
      </g>
      <text x="15" y="322" fill="#475569" font-size="11" font-weight="700">Manager clicks Approve / Reject</text>
    </g>

    <!-- Outputs Box -->
    <g transform="translate(15, 430)">
      <rect width="270" height="455" rx="12" fill="#ffffff" stroke="#059669" stroke-width="2"/>
      <text x="15" y="28" fill="#065f46" font-size="15" font-weight="900">Enterprise Outputs</text>

      <g transform="translate(12, 45)">
        <rect width="246" height="95" rx="8" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.5"/>
        <text x="12" y="22" fill="#0369a1" font-size="13" font-weight="900">📝 Audit Ledger</text>
        <text x="12" y="42" fill="#0f172a" font-size="11" font-weight="700">• Persisted in 'audit_logs'</text>
        <text x="12" y="60" fill="#0f172a" font-size="11" font-weight="700">• User, role, tool &amp; params</text>
        <text x="12" y="78" fill="#0f172a" font-size="11" font-weight="700">• Forensic compliance trail</text>
      </g>

      <g transform="translate(12, 150)">
        <rect width="246" height="95" rx="8" fill="#f0fdf4" stroke="#15803d" stroke-width="1.5"/>
        <text x="12" y="22" fill="#15803d" font-size="13" font-weight="900">📑 Official Reports</text>
        <text x="12" y="42" fill="#0f172a" font-size="11" font-weight="700">• ReportLab PDF Documents</text>
        <text x="12" y="60" fill="#0f172a" font-size="11" font-weight="700">• OpenPyXL Excel Spreadsheets</text>
        <text x="12" y="78" fill="#0f172a" font-size="11" font-weight="700">• Instant HTTP Download URL</text>
      </g>

      <g transform="translate(12, 255)">
        <rect width="246" height="95" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
        <text x="12" y="22" fill="#1d4ed8" font-size="13" font-weight="900">⚡ Live WebSocket Stream</text>
        <text x="12" y="42" fill="#0f172a" font-size="11" font-weight="700">• Protocol: /ws/chat</text>
        <text x="12" y="60" fill="#0f172a" font-size="11" font-weight="700">• Node execution status</text>
        <text x="12" y="78" fill="#0f172a" font-size="11" font-weight="700">• Real-time token streaming</text>
      </g>

      <g transform="translate(12, 360)">
        <rect width="246" height="75" rx="8" fill="#0f172a"/>
        <text x="123" y="30" fill="#ffffff" font-size="14" font-weight="900" text-anchor="middle">👤 User Workspace</text>
        <text x="123" y="54" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">Grounded Answer &amp; Live DB Commit</text>
      </g>
    </g>
  </g>

</svg>'''
    return svg

def main():
    svg_data = create_widescreen_svg()
    
    # Save SVG
    svg_path = r'C:\Users\HP\Downloads\frontend\proposed_methodology_widescreen.svg'
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print('Wrote widescreen SVG:', svg_path)

    # HTML wrapper for Chrome rendering
    html_path = r'C:\Users\HP\Downloads\frontend\backend\reports\methodology_widescreen_render.html'
    html_content = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ background: #ffffff; display: flex; justify-content: center; align-items: center; width: 1920px; height: 1080px; overflow: hidden; }}
</style>
</head>
<body>
{svg_data}
</body>
</html>'''
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print('Wrote widescreen HTML:', html_path)

    # Render PNG at 1920x1080
    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    out_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_widescreen.png'
    
    cmd = [
        chrome_path,
        '--headless=new',
        '--no-sandbox',
        '--disable-gpu',
        '--disable-dev-shm-usage',
        '--window-size=1920,1080',
        f'--screenshot={out_png}',
        f'file:///{html_path.replace(os.sep, "/")}'
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print('Chrome code for widescreen methodology:', res.returncode)
    
    if os.path.exists(out_png):
        print(f'Rendered Widescreen PNG! Size: {os.path.getsize(out_png):,} bytes')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\backend\reports\proposed_methodology_widescreen.png')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\frontend\public\proposed_methodology_widescreen.png')
        shutil.copy(out_png, r'C:\Users\HP\.gemini\antigravity\brain\101d6728-81d2-4307-bd44-5a99d3d170a0\proposed_methodology_widescreen.png')

if __name__ == '__main__':
    main()
