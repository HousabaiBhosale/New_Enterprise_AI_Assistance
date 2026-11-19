import os
import subprocess
import shutil

def create_block_diagram_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <!-- Shadow filter -->
    <filter id="blockShadow" x="-3%" y="-5%" width="106%" height="112%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000000" flood-opacity="0.10"/>
    </filter>

    <!-- Header Gradient -->
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020617"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>

    <!-- Arrow Markers -->
    <marker id="arrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f172a" />
    </marker>
    <marker id="arrowBlue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8" />
    </marker>
    <marker id="arrowPurple" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#6d28d9" />
    </marker>
    <marker id="arrowOrange" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#c2410c" />
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#15803d" />
    </marker>
  </defs>

  <!-- ============================================================== -->
  <!-- 1. HEADER BANNER                                               -->
  <!-- ============================================================== -->
  <g transform="translate(160, 20)" filter="url(#blockShadow)">
    <rect width="1600" height="90" rx="45" fill="url(#headerGrad)" stroke="#38bdf8" stroke-width="3"/>
    <text x="800" y="44" fill="#ffffff" font-size="30" font-weight="900" font-family="Georgia, serif" text-anchor="middle" letter-spacing="1">SYSTEM ARCHITECTURE BLOCK DIAGRAM</text>
    <text x="800" y="74" fill="#38bdf8" font-size="19" font-weight="800" text-anchor="middle">ResolveX – Modular Subsystems, Interfaces &amp; Data Pathways</text>
  </g>

  <!-- ============================================================== -->
  <!-- 2. LEFT COLUMN: CLIENT & API GATEWAY TIERS                     -->
  <!-- ============================================================== -->
  <!-- Block 1: Client Presentation Tier -->
  <g transform="translate(60, 130)" filter="url(#blockShadow)">
    <rect width="570" height="420" rx="16" fill="#f0f9ff" stroke="#0284c7" stroke-width="3.5"/>
    <rect x="20" y="16" width="48" height="48" rx="10" fill="#0284c7"/>
    <text x="44" y="48" fill="#ffffff" font-size="24" text-anchor="middle">💻</text>
    <text x="80" y="38" fill="#0c4a6e" font-size="20" font-weight="900">1. Client Presentation Tier (React 19)</text>
    <text x="80" y="58" fill="#0f172a" font-size="13" font-weight="700">Single Page Application • Vite HMR • Tailwind CSS</text>

    <!-- Sub-components -->
    <g transform="translate(20, 80)">
      <rect width="530" height="65" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="25" y="28" fill="#0369a1" font-size="16" font-weight="900">Conversational Workspace (Chat.jsx)</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">Real-time chat UI, suggestion pills, multi-agent stepper visualizer</text>
    </g>
    <g transform="translate(20, 155)">
      <rect width="530" height="65" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="25" y="28" fill="#0369a1" font-size="16" font-weight="900">Department Dashboards (HR, Sales, Support)</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">Metrics cards, Chart.js revenue trends, order/ticket management</text>
    </g>
    <g transform="translate(20, 230)">
      <rect width="530" height="65" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="25" y="28" fill="#0369a1" font-size="16" font-weight="900">Human-in-the-Loop Approvals Hub (Approvals.jsx)</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">Manager authorization queue for high-value orders &amp; extended leaves</text>
    </g>
    <g transform="translate(20, 305)">
      <rect width="530" height="95" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="25" y="28" fill="#0369a1" font-size="16" font-weight="900">Network Clients</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">• HTTP REST Client (Axios) for CRUD operations &amp; JWT</text>
      <text x="25" y="72" fill="#0f172a" font-size="13" font-weight="700">• Native WebSocket Client for bidirectional token &amp; state streaming</text>
    </g>
  </g>

  <!-- Block 2: API Gateway & Security Tier -->
  <g transform="translate(60, 580)" filter="url(#blockShadow)">
    <rect width="570" height="460" rx="16" fill="#e0f2fe" stroke="#0369a1" stroke-width="3.5"/>
    <rect x="20" y="16" width="48" height="48" rx="10" fill="#0369a1"/>
    <text x="44" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🔒</text>
    <text x="80" y="38" fill="#082f49" font-size="20" font-weight="900">2. API Gateway &amp; Security (FastAPI)</text>
    <text x="80" y="58" fill="#0f172a" font-size="13" font-weight="700">Async ASGI Server • Python 3.10 • Uvicorn</text>

    <!-- Sub-components -->
    <g transform="translate(20, 80)">
      <rect width="530" height="75" rx="10" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
      <text x="25" y="28" fill="#075985" font-size="16" font-weight="900">JWT Authentication Middleware (auth.py)</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">Stateless bearer token validation, password hashing (PBKDF2/SHA-256),</text>
      <text x="25" y="68" fill="#0f172a" font-size="13" font-weight="700">and user claims extraction</text>
    </g>
    <g transform="translate(20, 165)">
      <rect width="530" height="85" rx="10" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
      <text x="25" y="28" fill="#075985" font-size="16" font-weight="900">Role-Based Access Control (RBAC) Matrix</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">Strict permission gates across 5 roles:</text>
      <text x="25" y="72" fill="#0369a1" font-size="12" font-weight="900">[ADMIN] • [HR MANAGER] • [SALES DIRECTOR] • [SUPPORT LEAD] • [EMPLOYEE]</text>
    </g>
    <g transform="translate(20, 260)">
      <rect width="530" height="85" rx="10" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
      <text x="25" y="28" fill="#075985" font-size="16" font-weight="900">WebSocket Streaming Manager (/ws/chat)</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">Manages persistent socket connections, serializes agent execution steps,</text>
      <text x="25" y="70" fill="#0f172a" font-size="13" font-weight="700">and streams real-time tokens to the active user session</text>
    </g>
    <g transform="translate(20, 355)">
      <rect width="530" height="85" rx="10" fill="#ffffff" stroke="#0369a1" stroke-width="2"/>
      <text x="25" y="28" fill="#075985" font-size="16" font-weight="900">REST Endpoints Router (main.py)</text>
      <text x="25" y="50" fill="#0f172a" font-size="13" font-weight="700">• /auth/login • /chat • /api/approvals • /api/reports/download</text>
      <text x="25" y="70" fill="#0f172a" font-size="13" font-weight="700">• /api/metrics • /api/employees • /api/orders • /api/tickets</text>
    </g>
  </g>

  <!-- Bi-directional connection: Client <-> Gateway -->
  <line x1="345" y1="550" x2="345" y2="580" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)" marker-start="url(#arrow)"/>

  <!-- ============================================================== -->
  <!-- 3. MIDDLE COLUMN: AGENTIC ORCHESTRATION & LLM REASONING       -->
  <!-- ============================================================== -->
  <!-- Horizontal connection: Gateway -> Orchestration -->
  <line x1="630" y1="340" x2="685" y2="340" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- Block 3: Multi-Agent Orchestration Layer (LangGraph) -->
  <g transform="translate(685, 130)" filter="url(#blockShadow)">
    <rect width="550" height="520" rx="16" fill="#ede9fe" stroke="#6d28d9" stroke-width="3.5"/>
    <rect x="20" y="16" width="48" height="48" rx="10" fill="#6d28d9"/>
    <text x="44" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🤖</text>
    <text x="80" y="38" fill="#3b0764" font-size="20" font-weight="900">3. Multi-Agent Orchestration (LangGraph)</text>
    <text x="80" y="58" fill="#0f172a" font-size="13" font-weight="700">StateGraph Framework • Typed State • Dynamic Routing</text>

    <!-- Supervisor Node -->
    <g transform="translate(20, 80)">
      <rect width="510" height="90" rx="10" fill="#ffffff" stroke="#7c3aed" stroke-width="2.5"/>
      <text x="20" y="28" fill="#5b21b6" font-size="16" font-weight="900">Supervisor / Coordinator Agent (coordinator.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Evaluates user intent: HR, Sales, Support, or General query</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• Verifies role permissions before delegating conversation state</text>
    </g>

    <!-- 3 Specialist Nodes -->
    <g transform="translate(20, 185)">
      <rect width="510" height="95" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
      <text x="20" y="28" fill="#064e3b" font-size="16" font-weight="900">👥 HR Specialist Node (hr_agent.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Tools: apply_leave_request, check_leave_balance, get_leave_history</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• RAG: query_hr_policy() via Qdrant semantic collection</text>
      <text x="20" y="88" fill="#15803d" font-size="12" font-weight="900">ReAct Loop: Generates formal leave applications &amp; balance checks</text>
    </g>

    <g transform="translate(20, 295)">
      <rect width="510" height="95" rx="10" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>
      <text x="20" y="28" fill="#1e3a8a" font-size="16" font-weight="900">📈 Sales Specialist Node (sales_agent.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Tools: create_sales_order, get_sales_revenue, get_customer_orders</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• RAG: query_sales_playbook() for discount thresholds &amp; tiers</text>
      <text x="20" y="88" fill="#1d4ed8" font-size="12" font-weight="900">Deterministic SQL: Live revenue aggregation &amp; order history</text>
    </g>

    <g transform="translate(20, 405)">
      <rect width="510" height="95" rx="10" fill="#fce7f3" stroke="#be185d" stroke-width="2.5"/>
      <text x="20" y="28" fill="#831843" font-size="16" font-weight="900">🎧 Support Specialist Node (support_agent.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Tools: create_support_ticket, get_ticket_status, escalate_ticket</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• RAG: query_support_sop() for troubleshooting guides &amp; triage</text>
      <text x="20" y="88" fill="#be185d" font-size="12" font-weight="900">Incident Triage: Automated priority scoring &amp; human escalation</text>
    </g>
  </g>

  <!-- Block 4: Reasoning & Embedding Subsystem -->
  <g transform="translate(685, 680)" filter="url(#blockShadow)">
    <rect width="550" height="360" rx="16" fill="#fef08a" stroke="#ca8a04" stroke-width="3.5"/>
    <rect x="20" y="16" width="48" height="48" rx="10" fill="#a16207"/>
    <text x="44" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🧠</text>
    <text x="80" y="38" fill="#713f12" font-size="20" font-weight="900">4. LLM &amp; Embeddings Subsystem</text>
    <text x="80" y="58" fill="#0f172a" font-size="13" font-weight="700">Groq Cloud • FastEmbed • LangChain Core</text>

    <!-- Sub-components -->
    <g transform="translate(20, 80)">
      <rect width="510" height="75" rx="10" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="20" y="28" fill="#854d0e" font-size="16" font-weight="900">Groq API Cloud Inference Engine</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Qwen-2.5-32B &amp; Llama-3-70B model execution</text>
      <text x="20" y="68" fill="#0f172a" font-size="13" font-weight="700">• Sub-second token generation for interactive enterprise chat</text>
    </g>
    <g transform="translate(20, 165)">
      <rect width="510" height="75" rx="10" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="20" y="28" fill="#854d0e" font-size="16" font-weight="900">FastEmbed Dense Vectorizer (vector_store.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Local lightweight BAAI/bge-small-en-v1.5 embedding engine</text>
      <text x="20" y="68" fill="#0f172a" font-size="13" font-weight="700">• Transforms text chunks into 384-dimensional dense vectors</text>
    </g>
    <g transform="translate(20, 250)">
      <rect width="510" height="85" rx="10" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="20" y="28" fill="#854d0e" font-size="16" font-weight="900">ReAct Prompt &amp; Grounding Harness</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Binds structured tool definitions with JSON parameter validation</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• Enforces zero-hallucination ground truth from live DB records</text>
    </g>
  </g>

  <!-- Bi-directional: Orchestration <-> LLM Subsystem -->
  <line x1="960" y1="650" x2="960" y2="680" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)" marker-start="url(#arrow)"/>

  <!-- ============================================================== -->
  <!-- 4. RIGHT COLUMN: DATA STORAGE & GOVERNANCE TIERS               -->
  <!-- ============================================================== -->
  <!-- Horizontal connection: Orchestration -> Persistence -->
  <line x1="1235" y1="340" x2="1290" y2="340" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- Block 5: Dual Data Persistence Tier -->
  <g transform="translate(1290, 130)" filter="url(#blockShadow)">
    <rect width="570" height="420" rx="16" fill="#ffedd5" stroke="#ea580c" stroke-width="3.5"/>
    <rect x="20" y="16" width="48" height="48" rx="10" fill="#ea580c"/>
    <text x="44" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🗄️</text>
    <text x="80" y="38" fill="#7c2d12" font-size="20" font-weight="900">5. Dual Data Persistence Tier</text>
    <text x="80" y="58" fill="#0f172a" font-size="13" font-weight="700">Relational SQL + High-Performance Vector Database</text>

    <!-- Sub-components -->
    <g transform="translate(20, 80)">
      <rect width="530" height="150" rx="10" fill="#ffffff" stroke="#ea580c" stroke-width="2"/>
      <text x="20" y="28" fill="#9a3412" font-size="16" font-weight="900">Relational DB: PostgreSQL / SQLite (database.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• PostgreSQL for enterprise production Docker deployment</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• SQLite fallback (enterprise.db) for zero-dependency local execution</text>
      <text x="20" y="90" fill="#0f172a" font-size="13" font-weight="700">• SQLAlchemy 2.0 ORM: Employees, LeaveRequests, Customers, Products,</text>
      <text x="20" y="110" fill="#0f172a" font-size="13" font-weight="700">  Orders, SupportTickets, ApprovalRequests, AuditLogs</text>
      <text x="20" y="132" fill="#9a3412" font-size="12" font-weight="900">ACID Compliance: Full data integrity, rollbacks &amp; relationships</text>
    </g>

    <g transform="translate(20, 245)">
      <rect width="530" height="150" rx="10" fill="#ffffff" stroke="#ea580c" stroke-width="2"/>
      <text x="20" y="28" fill="#9a3412" font-size="16" font-weight="900">Vector DB: Qdrant Vector Store (vector_store.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Collection: 'enterprise_docs' (Cosine similarity distance)</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• Document Knowledge Store:</text>
      <text x="20" y="90" fill="#0f172a" font-size="13" font-weight="700">  - hr_policy.md (leave allocation, holidays, benefits)</text>
      <text x="20" y="110" fill="#0f172a" font-size="13" font-weight="700">  - sales_playbook.md (discounts, enterprise volume tiers)</text>
      <text x="20" y="130" fill="#0f172a" font-size="13" font-weight="700">  - support_sop.md (triage, SLA guidelines, escalations)</text>
    </g>
  </g>

  <!-- Block 6: Governance, Safety & Delivery Tier -->
  <g transform="translate(1290, 580)" filter="url(#blockShadow)">
    <rect width="570" height="460" rx="16" fill="#f0fdf4" stroke="#15803d" stroke-width="3.5"/>
    <rect x="20" y="16" width="48" height="48" rx="10" fill="#15803d"/>
    <text x="44" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🛡️</text>
    <text x="80" y="38" fill="#064e3b" font-size="20" font-weight="900">6. Governance, Safety &amp; Reporting</text>
    <text x="80" y="58" fill="#0f172a" font-size="13" font-weight="700">Human-in-the-Loop • Audit Ledger • Report Engine</text>

    <!-- Sub-components -->
    <g transform="translate(20, 80)">
      <rect width="530" height="110" rx="10" fill="#ffffff" stroke="#e11d48" stroke-width="2.5"/>
      <text x="20" y="28" fill="#9f1239" font-size="16" font-weight="900">Human-in-the-Loop (HITL) Safety Gate</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Autonomous validation: blocks high-risk state changes</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• Thresholds: Leave &gt; 3 days | Orders &gt; $1,000 | Critical escalations</text>
      <text x="20" y="92" fill="#9f1239" font-size="13" font-weight="900">Manager Actions: [Approve -&gt; Commit] or [Reject -&gt; Rollback]</text>
    </g>

    <g transform="translate(20, 205)">
      <rect width="530" height="105" rx="10" fill="#ffffff" stroke="#15803d" stroke-width="2"/>
      <text x="20" y="28" fill="#065f46" font-size="16" font-weight="900">Tamper-Evident Audit Ledger (audit.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• Persisted to 'audit_logs' table on every agent action</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• Records: timestamp, user_id, role, agent_name, tool_called, parameters</text>
      <text x="20" y="90" fill="#065f46" font-size="13" font-weight="900">Enterprise Compliance: Non-repudiation &amp; operational forensics</text>
    </g>

    <g transform="translate(20, 325)">
      <rect width="530" height="110" rx="10" fill="#ffffff" stroke="#15803d" stroke-width="2"/>
      <text x="20" y="28" fill="#065f46" font-size="16" font-weight="900">Automated Document Generation Engine (reporting.py)</text>
      <text x="20" y="50" fill="#0f172a" font-size="13" font-weight="700">• ReportLab Engine: Generates formal PDF documents with tables</text>
      <text x="20" y="70" fill="#0f172a" font-size="13" font-weight="700">• OpenPyXL Engine: Generates structured Excel (.xlsx) workbooks</text>
      <text x="20" y="92" fill="#065f46" font-size="13" font-weight="900">Direct Download: Returns instant authenticated HTTP download link</text>
    </g>
  </g>

  <!-- Bi-directional: Persistence <-> Governance -->
  <line x1="1575" y1="550" x2="1575" y2="580" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)" marker-start="url(#arrow)"/>

</svg>'''
    return svg

def main():
    svg_data = create_block_diagram_svg()
    
    # 1. Save SVG
    svg_path = r'C:\Users\HP\Downloads\frontend\system_block_diagram_resolvex.svg'
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print('Wrote block diagram SVG:', svg_path)

    # 2. HTML wrapper for Chrome rendering
    html_path = r'C:\Users\HP\Downloads\frontend\backend\reports\block_diagram_render.html'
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
    print('Wrote block diagram HTML:', html_path)

    # 3. Render PNG at 1920x1080 via Chrome
    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    out_png = r'C:\Users\HP\Downloads\frontend\system_block_diagram_resolvex.png'
    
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
    print('Chrome code for block diagram:', res.returncode)
    
    if os.path.exists(out_png):
        print(f'Rendered Block Diagram PNG! Size: {os.path.getsize(out_png):,} bytes')
        # Copy to backend reports and public
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\backend\reports\system_block_diagram_resolvex.png')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\frontend\public\system_block_diagram_resolvex.png')
        shutil.copy(out_png, r'C:\Users\HP\.gemini\antigravity\brain\101d6728-81d2-4307-bd44-5a99d3d170a0\system_block_diagram_resolvex.png')

if __name__ == '__main__':
    main()
