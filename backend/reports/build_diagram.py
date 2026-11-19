import os
import subprocess

def create_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1720" width="1920" height="1720" style="background:#ffffff; font-family:'Segoe UI', system-ui, -apple-system, sans-serif;">
  <defs>
    <!-- Shadow filters -->
    <filter id="cardShadow" x="-10%" y="-10%" width="120%" height="125%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#0f172a" flood-opacity="0.06"/>
    </filter>
    <filter id="bannerShadow" x="-5%" y="-10%" width="110%" height="130%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="5" stdDeviation="8" flood-color="#0f172a" flood-opacity="0.15"/>
    </filter>
    
    <!-- Gradients -->
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1e36"/>
      <stop offset="100%" stop-color="#1e3a5f"/>
    </linearGradient>
    <linearGradient id="pillGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1e3a5f"/>
      <stop offset="100%" stop-color="#0b1e36"/>
    </linearGradient>
    
    <!-- Arrow Markers -->
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e3a5f" />
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669" />
    </marker>
    <marker id="arrowOrange" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706" />
    </marker>
    <marker id="arrowDashed" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b" />
    </marker>
  </defs>

  <!-- ========================================== -->
  <!-- 1. HEADER BANNER                           -->
  <!-- ========================================== -->
  <g transform="translate(380, 25)" filter="url(#bannerShadow)">
    <rect width="1160" height="95" rx="47" fill="url(#headerGrad)"/>
    <text x="580" y="46" fill="#ffffff" font-size="28" font-weight="bold" font-family="Georgia, serif" text-anchor="middle" letter-spacing="0.5">Proposed Methodology</text>
    <text x="580" y="76" fill="#93c5fd" font-size="18" font-weight="600" text-anchor="middle">ResolveX – Multi-Agent Enterprise AI Assistant with LangGraph &amp; RAG</text>
  </g>

  <!-- ========================================== -->
  <!-- 2. TIER 1: KNOWLEDGE INGESTION & VECTOR DB -->
  <!-- ========================================== -->
  <!-- Left Box: Enterprise Documents -->
  <g transform="translate(80, 150)" filter="url(#cardShadow)">
    <rect width="520" height="135" rx="16" fill="#f5f0ff" stroke="#a855f7" stroke-width="2"/>
    <text x="260" y="32" fill="#581c87" font-size="17" font-weight="bold" text-anchor="middle">Enterprise Knowledge Documents</text>
    <!-- Doc Badges -->
    <g transform="translate(25, 48)">
      <rect width="105" height="34" rx="8" fill="#ffffff" stroke="#c084fc" stroke-width="1.5"/>
      <text x="52" y="22" fill="#6b21a8" font-size="12" font-weight="bold" text-anchor="middle">hr_policy.md</text>
    </g>
    <g transform="translate(140, 48)">
      <rect width="125" height="34" rx="8" fill="#ffffff" stroke="#c084fc" stroke-width="1.5"/>
      <text x="62" y="22" fill="#6b21a8" font-size="12" font-weight="bold" text-anchor="middle">sales_playbook.md</text>
    </g>
    <g transform="translate(275, 48)">
      <rect width="105" height="34" rx="8" fill="#ffffff" stroke="#c084fc" stroke-width="1.5"/>
      <text x="52" y="22" fill="#6b21a8" font-size="12" font-weight="bold" text-anchor="middle">support_sop.md</text>
    </g>
    <g transform="translate(390, 48)">
      <rect width="105" height="34" rx="8" fill="#ffffff" stroke="#c084fc" stroke-width="1.5"/>
      <text x="52" y="22" fill="#6b21a8" font-size="12" font-weight="bold" text-anchor="middle">security.md</text>
    </g>
    <text x="260" y="112" fill="#6b21a8" font-size="13" font-weight="500" text-anchor="middle">HR Policies | Sales Pricing &amp; Discounts | Support SOPs | Role Access</text>
  </g>

  <!-- Arrow: Docs -> Processing -->
  <line x1="600" y1="217" x2="680" y2="217" stroke="#1e3a5f" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- Middle Box: Document Processing -->
  <g transform="translate(685, 150)" filter="url(#cardShadow)">
    <rect width="550" height="135" rx="16" fill="#f0f9ff" stroke="#38bdf8" stroke-width="2"/>
    <text x="275" y="32" fill="#0369a1" font-size="17" font-weight="bold" text-anchor="middle">Document Ingestion &amp; Embeddings</text>
    <!-- Step 1: Chunking -->
    <g transform="translate(35, 50)">
      <rect width="215" height="60" rx="10" fill="#ffffff" stroke="#7dd3fc" stroke-width="1.5"/>
      <text x="107" y="26" fill="#0284c7" font-size="14" font-weight="bold" text-anchor="middle">Recursive Chunking</text>
      <text x="107" y="46" fill="#64748b" font-size="12" text-anchor="middle">Overlap: 50 | Chunk: 500 chars</text>
    </g>
    <!-- Arrow inside -->
    <line x1="260" y1="80" x2="295" y2="80" stroke="#0284c7" stroke-width="2" marker-end="url(#arrow)"/>
    <!-- Step 2: FastEmbed -->
    <g transform="translate(300, 50)">
      <rect width="215" height="60" rx="10" fill="#ffffff" stroke="#7dd3fc" stroke-width="1.5"/>
      <text x="107" y="26" fill="#0284c7" font-size="14" font-weight="bold" text-anchor="middle">FastEmbed (BGE-Small)</text>
      <text x="107" y="46" fill="#64748b" font-size="12" text-anchor="middle">Dense 384-dim Vectors</text>
    </g>
  </g>

  <!-- Arrow: Processing -> Qdrant -->
  <line x1="1235" y1="217" x2="1315" y2="217" stroke="#1e3a5f" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- Right Box: Qdrant Vector DB -->
  <g transform="translate(1320, 150)" filter="url(#cardShadow)">
    <rect width="520" height="135" rx="16" fill="#ecfdf5" stroke="#34d399" stroke-width="2"/>
    <text x="260" y="32" fill="#065f46" font-size="17" font-weight="bold" text-anchor="middle">Qdrant Vector Database</text>
    <!-- Cube Icon + Qdrant Badge -->
    <g transform="translate(140, 50)">
      <rect width="240" height="42" rx="10" fill="#ffffff" stroke="#10b981" stroke-width="1.5"/>
      <circle cx="28" cy="21" r="12" fill="#ef4444"/>
      <circle cx="22" cy="18" r="8" fill="#3b82f6"/>
      <text x="135" y="26" fill="#0f172a" font-size="17" font-weight="bold" text-anchor="middle">qdrant</text>
    </g>
    <text x="260" y="115" fill="#047857" font-size="13" font-weight="600" text-anchor="middle">Collection: 'enterprise_docs' (Payload filtered by agent)</text>
  </g>

  <!-- ========================================== -->
  <!-- 3. TIER 2: STRUCTURED DATABASE             -->
  <!-- ========================================== -->
  <g transform="translate(80, 315)" filter="url(#cardShadow)">
    <rect width="1760" height="100" rx="16" fill="#fff7ed" stroke="#fb923c" stroke-width="2"/>
    <!-- PostgreSQL Elephant Icon Simulation -->
    <rect x="35" y="25" width="50" height="50" rx="25" fill="#336791"/>
    <text x="60" y="56" fill="#ffffff" font-size="22" font-weight="bold" text-anchor="middle">🐘</text>
    <text x="105" y="44" fill="#9a3412" font-size="19" font-weight="bold">PostgreSQL / SQLite Database (SQLAlchemy ORM)</text>
    <text x="105" y="68" fill="#c2410c" font-size="14" font-weight="500">Live Enterprise Schemas: Employees | Leave Requests | Customers | Products | Sales Orders | Support Tickets | Audit Logs</text>
    <!-- Pill badges for tables on right -->
    <g transform="translate(1080, 32)">
      <rect width="125" height="36" rx="8" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
      <text x="62" y="23" fill="#9a3412" font-size="12" font-weight="bold" text-anchor="middle">HR: 8 Employees</text>
    </g>
    <g transform="translate(1215, 32)">
      <rect width="135" height="36" rx="8" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
      <text x="67" y="23" fill="#9a3412" font-size="12" font-weight="bold" text-anchor="middle">Sales: 26 Orders</text>
    </g>
    <g transform="translate(1360, 32)">
      <rect width="145" height="36" rx="8" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
      <text x="72" y="23" fill="#9a3412" font-size="12" font-weight="bold" text-anchor="middle">Support: 14 Tickets</text>
    </g>
    <g transform="translate(1515, 32)">
      <rect width="210" height="36" rx="8" fill="#ffffff" stroke="#fdba74" stroke-width="1.5"/>
      <text x="105" y="23" fill="#9a3412" font-size="12" font-weight="bold" text-anchor="middle">Approvals Hub: Pending Queue</text>
    </g>
  </g>

  <!-- ========================================== -->
  <!-- 4. TIER 3: USER QUERY & AUTHENTICATION     -->
  <!-- ========================================== -->
  <g transform="translate(80, 440)" filter="url(#cardShadow)">
    <rect width="1760" height="85" rx="16" fill="#f0f9ff" stroke="#38bdf8" stroke-width="2"/>
    <!-- Padlock icon -->
    <rect x="35" y="18" width="50" height="50" rx="12" fill="#0284c7"/>
    <text x="60" y="50" fill="#ffffff" font-size="24" font-weight="bold" text-anchor="middle">🔒</text>
    <text x="105" y="38" fill="#0369a1" font-size="18" font-weight="bold">Authentication &amp; Role-Based Access Control (FastAPI + JWT Bearer)</text>
    <text x="105" y="62" fill="#0284c7" font-size="13" font-weight="500">Secures incoming user queries from React 19 Frontend with stateless JSON Web Tokens and Departmental Permissions Matrix</text>
    <!-- Role badges -->
    <g transform="translate(1220, 24)">
      <rect width="90" height="36" rx="8" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.5"/>
      <text x="45" y="23" fill="#1e40af" font-size="12" font-weight="bold" text-anchor="middle">ADMIN</text>
    </g>
    <g transform="translate(1320, 24)">
      <rect width="90" height="36" rx="8" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5"/>
      <text x="45" y="23" fill="#15803d" font-size="12" font-weight="bold" text-anchor="middle">HR</text>
    </g>
    <g transform="translate(1420, 24)">
      <rect width="90" height="36" rx="8" fill="#e0f2fe" stroke="#0ea5e9" stroke-width="1.5"/>
      <text x="45" y="23" fill="#0369a1" font-size="12" font-weight="bold" text-anchor="middle">SALES</text>
    </g>
    <g transform="translate(1520, 24)">
      <rect width="100" height="36" rx="8" fill="#fce7f3" stroke="#ec4899" stroke-width="1.5"/>
      <text x="50" y="23" fill="#be185d" font-size="12" font-weight="bold" text-anchor="middle">SUPPORT</text>
    </g>
    <g transform="translate(1630, 24)">
      <rect width="105" height="36" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
      <text x="52" y="23" fill="#475569" font-size="12" font-weight="bold" text-anchor="middle">EMPLOYEE</text>
    </g>
  </g>

  <!-- Arrow: Auth -> Coordinator -->
  <line x1="960" y1="525" x2="960" y2="555" stroke="#1e3a5f" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 5. TIER 4: COORDINATOR / SUPERVISOR AGENT  -->
  <!-- ========================================== -->
  <g transform="translate(80, 560)" filter="url(#cardShadow)">
    <rect width="1760" height="90" rx="16" fill="#f5f3ff" stroke="#8b5cf6" stroke-width="2.5"/>
    <rect x="35" y="20" width="50" height="50" rx="12" fill="#7c3aed"/>
    <text x="60" y="52" fill="#ffffff" font-size="24" font-weight="bold" text-anchor="middle">🤖</text>
    <text x="105" y="40" fill="#4c1d95" font-size="19" font-weight="bold">Coordinator / Supervisor Agent (LangGraph StateGraph Routing)</text>
    <text x="105" y="65" fill="#6d28d9" font-size="14" font-weight="500">Performs Intent Classification, validates user role privileges, and delegates conversation state to domain specialist agents</text>
    <!-- Tech Tag -->
    <g transform="translate(1540, 26)">
      <rect width="185" height="38" rx="8" fill="#ede9fe" stroke="#a78bfa" stroke-width="1.5"/>
      <text x="92" y="24" fill="#5b21b6" font-size="13" font-weight="bold" text-anchor="middle">LangGraph StateGraph</text>
    </g>
  </g>

  <!-- 3 Routing Arrows from Coordinator to 3 Agents -->
  <line x1="360" y1="650" x2="360" y2="690" stroke="#10b981" stroke-width="2.5" marker-end="url(#arrowGreen)"/>
  <line x1="960" y1="650" x2="960" y2="690" stroke="#3b82f6" stroke-width="2.5" marker-end="url(#arrow)"/>
  <line x1="1560" y1="650" x2="1560" y2="690" stroke="#ec4899" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 6. TIER 5: SPECIALIST DOMAIN AGENTS        -->
  <!-- ========================================== -->
  <!-- HR Agent -->
  <g transform="translate(80, 695)" filter="url(#cardShadow)">
    <rect width="550" height="135" rx="16" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
    <circle cx="45" cy="35" r="18" fill="#10b981"/>
    <text x="45" y="42" fill="#ffffff" font-size="18" text-anchor="middle">👥</text>
    <text x="75" y="36" fill="#064e3b" font-size="18" font-weight="bold">HR Specialist Agent (LangGraph ReAct)</text>
    <text x="75" y="58" fill="#047857" font-size="12" font-weight="600">Assigned Node: 'hr_agent' | Role: HR &amp; Employee</text>
    <rect x="25" y="72" width="500" height="48" rx="8" fill="#ffffff" stroke="#6ee7b7" stroke-width="1.5"/>
    <text x="275" y="93" fill="#065f46" font-size="12" font-weight="bold" text-anchor="middle">Tools: apply_leave_request | check_leave_balance | get_leave_history</text>
    <text x="275" y="110" fill="#047857" font-size="11" text-anchor="middle">RAG: query_hr_policy (FastEmbed + Qdrant) | PDF/Excel Export</text>
  </g>

  <!-- Sales Agent -->
  <g transform="translate(685, 695)" filter="url(#cardShadow)">
    <rect width="550" height="135" rx="16" fill="#eff6ff" stroke="#3b82f6" stroke-width="2"/>
    <circle cx="45" cy="35" r="18" fill="#3b82f6"/>
    <text x="45" y="42" fill="#ffffff" font-size="18" text-anchor="middle">📈</text>
    <text x="75" y="36" fill="#1e3a8a" font-size="18" font-weight="bold">Sales Specialist Agent (LangGraph ReAct)</text>
    <text x="75" y="58" fill="#1d4ed8" font-size="12" font-weight="600">Assigned Node: 'sales_agent' | Role: Sales &amp; Admin</text>
    <rect x="25" y="72" width="500" height="48" rx="8" fill="#ffffff" stroke="#93c5fd" stroke-width="1.5"/>
    <text x="275" y="93" fill="#1e40af" font-size="12" font-weight="bold" text-anchor="middle">Tools: create_sales_order | get_sales_revenue | get_customer_orders</text>
    <text x="275" y="110" fill="#1d4ed8" font-size="11" text-anchor="middle">RAG: query_sales_playbook (Pricing &amp; Discounts) | PDF/Excel Export</text>
  </g>

  <!-- Support Agent -->
  <g transform="translate(1290, 695)" filter="url(#cardShadow)">
    <rect width="550" height="135" rx="16" fill="#fdf2f8" stroke="#ec4899" stroke-width="2"/>
    <circle cx="45" cy="35" r="18" fill="#ec4899"/>
    <text x="45" y="42" fill="#ffffff" font-size="18" text-anchor="middle">🎧</text>
    <text x="75" y="36" fill="#831843" font-size="18" font-weight="bold">Support Specialist Agent (LangGraph ReAct)</text>
    <text x="75" y="58" fill="#be185d" font-size="12" font-weight="600">Assigned Node: 'support_agent' | Role: Support &amp; Admin</text>
    <rect x="25" y="72" width="500" height="48" rx="8" fill="#ffffff" stroke="#f472b6" stroke-width="1.5"/>
    <text x="275" y="93" fill="#9d174d" font-size="12" font-weight="bold" text-anchor="middle">Tools: create_support_ticket | get_ticket_status | escalate_ticket</text>
    <text x="275" y="110" fill="#be185d" font-size="11" text-anchor="middle">RAG: query_support_sop (Troubleshooting SOPs) | PDF/Excel Export</text>
  </g>

  <!-- 3 Convergence Lines into LLM Reasoning -->
  <line x1="355" y1="830" x2="800" y2="865" stroke="#1e3a5f" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="960" y1="830" x2="960" y2="865" stroke="#1e3a5f" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="1565" y1="830" x2="1120" y2="865" stroke="#1e3a5f" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 7. TIER 6: LLM REASONING ENGINE            -->
  <!-- ========================================== -->
  <g transform="translate(80, 870)" filter="url(#cardShadow)">
    <rect width="1760" height="85" rx="16" fill="#fefce8" stroke="#eab308" stroke-width="2"/>
    <rect x="35" y="18" width="50" height="50" rx="12" fill="#ca8a04"/>
    <text x="60" y="52" fill="#ffffff" font-size="24" font-weight="bold" text-anchor="middle">🧠</text>
    <text x="105" y="38" fill="#713f12" font-size="18" font-weight="bold">LLM Reasoning Engine (Groq: Qwen-2.5-32B / Llama-3-70B)</text>
    <text x="105" y="62" fill="#854d0e" font-size="13" font-weight="500">Autonomous ReAct Loop: Interleaves reasoning with deterministic tool calls; grounds answers in Qdrant context &amp; live SQL records</text>
    <g transform="translate(1420, 24)">
      <rect width="305" height="38" rx="8" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5"/>
      <text x="152" y="24" fill="#713f12" font-size="12" font-weight="bold" text-anchor="middle">Grounding: Zero-Hallucination SQL / RAG</text>
    </g>
  </g>

  <!-- Arrow: Reasoning -> Controlled Tools -->
  <line x1="960" y1="955" x2="960" y2="985" stroke="#1e3a5f" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 8. TIER 7: CONTROLLED TOOLS / APIS         -->
  <!-- ========================================== -->
  <g transform="translate(80, 990)" filter="url(#cardShadow)">
    <rect width="1760" height="155" rx="16" fill="#f0fdf4" stroke="#22c55e" stroke-width="2"/>
    <text x="880" y="30" fill="#14532d" font-size="18" font-weight="bold" text-anchor="middle">Controlled Deterministic Enterprise Tools &amp; APIs</text>
    
    <!-- Tool 1: Leave Management -->
    <g transform="translate(45, 48)">
      <rect width="300" height="85" rx="12" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
      <rect x="20" y="15" width="40" height="55" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
      <text x="40" y="50" font-size="20" text-anchor="middle">📄</text>
      <text x="75" y="38" fill="#14532d" font-size="15" font-weight="bold">Leave Application</text>
      <text x="75" y="58" fill="#166534" font-size="11">apply_leave_request()</text>
      <text x="75" y="74" fill="#64748b" font-size="11">check_leave_balance()</text>
    </g>

    <!-- Tool 2: Sales Orders -->
    <g transform="translate(385, 48)">
      <rect width="300" height="85" rx="12" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
      <rect x="20" y="15" width="40" height="55" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
      <text x="40" y="50" font-size="20" text-anchor="middle">🛒</text>
      <text x="75" y="38" fill="#14532d" font-size="15" font-weight="bold">Order Placement</text>
      <text x="75" y="58" fill="#166534" font-size="11">create_sales_order()</text>
      <text x="75" y="74" fill="#64748b" font-size="11">get_customer_orders()</text>
    </g>

    <!-- Tool 3: Ticket Creation -->
    <g transform="translate(725, 48)">
      <rect width="300" height="85" rx="12" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
      <rect x="20" y="15" width="40" height="55" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
      <text x="40" y="50" font-size="20" text-anchor="middle">🎫</text>
      <text x="75" y="38" fill="#14532d" font-size="15" font-weight="bold">Ticket Creation</text>
      <text x="75" y="58" fill="#166534" font-size="11">create_support_ticket()</text>
      <text x="75" y="74" fill="#64748b" font-size="11">get_ticket_status()</text>
    </g>

    <!-- Tool 4: SQL Data Analytics -->
    <g transform="translate(1065, 48)">
      <rect width="300" height="85" rx="12" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
      <rect x="20" y="15" width="40" height="55" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
      <text x="40" y="50" font-size="20" text-anchor="middle">🗄️</text>
      <text x="75" y="38" fill="#14532d" font-size="15" font-weight="bold">Data Retrieval</text>
      <text x="75" y="58" fill="#166534" font-size="11">get_sales_revenue()</text>
      <text x="75" y="74" fill="#64748b" font-size="11">SQL Aggregation Queries</text>
    </g>

    <!-- Tool 5: Report Generation -->
    <g transform="translate(1405, 48)">
      <rect width="310" height="85" rx="12" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
      <rect x="20" y="15" width="40" height="55" rx="6" fill="#ecfdf5" stroke="#10b981" stroke-width="1.5"/>
      <text x="40" y="50" font-size="20" text-anchor="middle">📊</text>
      <text x="75" y="38" fill="#14532d" font-size="15" font-weight="bold">Report Generation</text>
      <text x="75" y="58" fill="#166534" font-size="11">generate_pdf_report()</text>
      <text x="75" y="74" fill="#64748b" font-size="11">generate_excel_report()</text>
    </g>
  </g>

  <!-- Arrow: Tools -> Validation -->
  <line x1="960" y1="1145" x2="960" y2="1175" stroke="#1e3a5f" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 9. TIER 8: VALIDATION & HITL REVIEW GATE   -->
  <!-- ========================================== -->
  <!-- Left Box: Validate User Inputs -->
  <g transform="translate(80, 1180)" filter="url(#cardShadow)">
    <rect width="900" height="150" rx="16" fill="#fff1f2" stroke="#f43f5e" stroke-width="2"/>
    <rect x="30" y="22" width="45" height="45" rx="10" fill="#f43f5e"/>
    <text x="52" y="52" fill="#ffffff" font-size="22" text-anchor="middle">🛡️</text>
    <text x="90" y="42" fill="#881337" font-size="17" font-weight="bold">Validate User Inputs &amp; Safety Thresholds</text>
    <text x="90" y="62" fill="#9f1239" font-size="12" font-weight="500">Autonomous parameter checks before committing state changes to database</text>
    <!-- Threshold boxes inside -->
    <g transform="translate(30, 80)">
      <rect width="260" height="50" rx="8" fill="#ffffff" stroke="#fda4af" stroke-width="1.5"/>
      <text x="130" y="24" fill="#9f1239" font-size="12" font-weight="bold" text-anchor="middle">HR: Leave Days ≤ 3</text>
      <text x="130" y="42" fill="#64748b" font-size="11" text-anchor="middle">(&gt; 3 days requires approval)</text>
    </g>
    <g transform="translate(310, 80)">
      <rect width="260" height="50" rx="8" fill="#ffffff" stroke="#fda4af" stroke-width="1.5"/>
      <text x="130" y="24" fill="#9f1239" font-size="12" font-weight="bold" text-anchor="middle">Sales: Order Value ≤ $1,000</text>
      <text x="130" y="42" fill="#64748b" font-size="11" text-anchor="middle">(&gt; $1,000 requires Sales Director)</text>
    </g>
    <g transform="translate(590, 80)">
      <rect width="280" height="50" rx="8" fill="#ffffff" stroke="#fda4af" stroke-width="1.5"/>
      <text x="140" y="24" fill="#9f1239" font-size="12" font-weight="bold" text-anchor="middle">Support: Standard Tickets</text>
      <text x="140" y="42" fill="#64748b" font-size="11" text-anchor="middle">(Critical escalated to Tier-2 Lead)</text>
    </g>
  </g>

  <!-- Path: If Safe -> Authorized -->
  <line x1="980" y1="1225" x2="1080" y2="1225" stroke="#059669" stroke-width="2.5" marker-end="url(#arrowGreen)"/>
  <text x="1030" y="1215" fill="#047857" font-size="11" font-weight="bold" text-anchor="middle">Safe (≤ Max)</text>

  <!-- Box: Authorized -->
  <g transform="translate(1090, 1180)" filter="url(#cardShadow)">
    <rect width="750" height="65" rx="14" fill="#ecfdf5" stroke="#10b981" stroke-width="2"/>
    <circle cx="35" cy="32" r="16" fill="#10b981"/>
    <text x="35" y="39" fill="#ffffff" font-size="18" font-weight="bold" text-anchor="middle">✓</text>
    <text x="65" y="32" fill="#064e3b" font-size="16" font-weight="bold">Auto-Authorized &amp; Committed to SQL</text>
    <text x="65" y="52" fill="#047857" font-size="12">Execute immediate transaction: Leave balance deducted, Order # recorded, or Ticket opened</text>
  </g>

  <!-- Path: If Exceeds Threshold -> Human Review -->
  <path d="M 530 1330 L 530 1345 L 1090 1345" fill="none" stroke="#d97706" stroke-width="2" marker-end="url(#arrowOrange)"/>
  <text x="800" y="1340" fill="#b45309" font-size="11" font-weight="bold" text-anchor="middle">High-Risk (&gt; Threshold): Pending Manager Authorization</text>

  <!-- Box: Human Review & Decision -->
  <g transform="translate(1090, 1265)" filter="url(#cardShadow)">
    <rect width="750" height="65" rx="14" fill="#fff7ed" stroke="#f97316" stroke-width="2"/>
    <circle cx="35" cy="32" r="16" fill="#f97316"/>
    <text x="35" y="39" fill="#ffffff" font-size="18" text-anchor="middle">👤</text>
    <text x="65" y="30" fill="#7c2d12" font-size="15" font-weight="bold">Human-in-the-Loop (HITL) Approvals Hub</text>
    <text x="65" y="50" fill="#9a3412" font-size="11">Routed to Manager Dashboard: Approve (commits to SQL) OR Reject (cancels proposal)</text>
    <!-- Decision buttons inside -->
    <g transform="translate(560, 15)">
      <rect width="80" height="34" rx="6" fill="#22c55e"/>
      <text x="40" y="22" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">Approve</text>
    </g>
    <g transform="translate(650, 15)">
      <rect width="80" height="34" rx="6" fill="#ef4444"/>
      <text x="40" y="22" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">Reject</text>
    </g>
  </g>

  <!-- Arrow from Approve to Authorized -->
  <path d="M 1600 1265 L 1600 1245" fill="none" stroke="#10b981" stroke-width="2" marker-end="url(#arrowGreen)"/>
  
  <!-- Dashed feedback if rejected -->
  <path d="M 1690 1330 L 1690 1370 L 80 1370" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 5"/>
  <text x="1550" y="1362" fill="#64748b" font-size="11" font-weight="600">If Rejected: Action Cancelled &amp; Logged</text>

  <!-- Arrow down to Outputs -->
  <line x1="960" y1="1370" x2="960" y2="1395" stroke="#1e3a5f" stroke-width="2.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 10. TIER 9: ENTERPRISE OUTPUTS & DELIVERY  -->
  <!-- ========================================== -->
  <!-- Output 1: Audit Logs -->
  <g transform="translate(80, 1400)" filter="url(#cardShadow)">
    <rect width="550" height="120" rx="16" fill="#f0f9ff" stroke="#38bdf8" stroke-width="2"/>
    <circle cx="45" cy="35" r="18" fill="#0284c7"/>
    <text x="45" y="42" fill="#ffffff" font-size="18" text-anchor="middle">📝</text>
    <text x="75" y="38" fill="#0369a1" font-size="17" font-weight="bold">Tamper-Evident Audit Ledger</text>
    <text x="75" y="60" fill="#0284c7" font-size="12" font-weight="600">Table: 'audit_logs' via SQLAlchemy ORM</text>
    <text x="75" y="82" fill="#475569" font-size="12">Records: Timestamp | User ID | Agent | Action | Details</text>
    <text x="75" y="100" fill="#64748b" font-size="11">Compliance &amp; Governance: Full forensic operational trail</text>
  </g>

  <!-- Output 2: Reports -->
  <g transform="translate(685, 1400)" filter="url(#cardShadow)">
    <rect width="550" height="120" rx="16" fill="#f0fdf4" stroke="#4ade80" stroke-width="2"/>
    <circle cx="45" cy="35" r="18" fill="#16a34a"/>
    <text x="45" y="42" fill="#ffffff" font-size="18" text-anchor="middle">📑</text>
    <text x="75" y="38" fill="#14532d" font-size="17" font-weight="bold">Automated PDF &amp; Excel Reports</text>
    <text x="75" y="60" fill="#15803d" font-size="12" font-weight="600">Engines: ReportLab (PDF) &amp; OpenPyXL (Excel)</text>
    <text x="75" y="82" fill="#475569" font-size="12">Types: HR Leave Ledger | Sales Revenue Summary | Support SOP</text>
    <text x="75" y="100" fill="#64748b" font-size="11">Direct HTTP download links delivered inline in chat</text>
  </g>

  <!-- Output 3: WebSockets Real-Time -->
  <g transform="translate(1290, 1400)" filter="url(#cardShadow)">
    <rect width="550" height="120" rx="16" fill="#eff6ff" stroke="#60a5fa" stroke-width="2"/>
    <circle cx="45" cy="35" r="18" fill="#2563eb"/>
    <text x="45" y="42" fill="#ffffff" font-size="18" text-anchor="middle">⚡</text>
    <text x="75" y="38" fill="#1e3a8a" font-size="17" font-weight="bold">Real-Time Streaming Updates</text>
    <text x="75" y="60" fill="#1d4ed8" font-size="12" font-weight="600">Protocol: FastAPI WebSockets (/ws/chat)</text>
    <text x="75" y="82" fill="#475569" font-size="12">Streams: Active Node State | Routing Stepper | Live Tokens</text>
    <text x="75" y="100" fill="#64748b" font-size="11">Zero latency synchronization with React 19 UI</text>
  </g>

  <!-- Arrows from all 3 Outputs down to Final User -->
  <line x1="355" y1="1520" x2="800" y2="1570" stroke="#1e3a5f" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="960" y1="1520" x2="960" y2="1570" stroke="#1e3a5f" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="1565" y1="1520" x2="1120" y2="1570" stroke="#1e3a5f" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- 11. TIER 10: USER SINK                     -->
  <!-- ========================================== -->
  <g transform="translate(560, 1575)" filter="url(#bannerShadow)">
    <rect width="800" height="90" rx="45" fill="url(#pillGrad)"/>
    <circle cx="65" cy="45" r="24" fill="#3b82f6"/>
    <text x="65" y="53" fill="#ffffff" font-size="24" text-anchor="middle">👤</text>
    <text x="110" y="40" fill="#ffffff" font-size="20" font-weight="bold">Enterprise User (React 19 Frontend Workspace)</text>
    <text x="110" y="66" fill="#93c5fd" font-size="14" font-weight="500">Conversational Response  •  Live SQL Ledger Update  •  Downloadable Reports</text>
  </g>

</svg>'''
    return svg

def main():
    svg_data = create_svg()
    
    # Save SVG file
    svg_paths = [
        r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex.svg',
        r'C:\Users\HP\Downloads\frontend\backend\reports\proposed_methodology_resolvex.svg',
        r'C:\Users\HP\Downloads\frontend\frontend\public\proposed_methodology_resolvex.svg'
    ]
    for p in svg_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(svg_data)
        print(f'Wrote SVG: {p}')

    # HTML wrapper for Chrome headless screenshot
    html_wrapper = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ background: #ffffff; display: flex; justify-content: center; align-items: center; width: 1920px; height: 1720px; overflow: hidden; }}
</style>
</head>
<body>
{svg_data}
</body>
</html>'''

    html_path = r'C:\Users\HP\Downloads\frontend\backend\reports\diagram_render.html'
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_wrapper)
    print(f'Wrote HTML: {html_path}')

    # Use Chrome to render PNG at full 1920x1720 resolution
    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    out_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex.png'
    
    cmd = [
        chrome_path,
        '--headless',
        '--disable-gpu',
        '--force-device-scale-factor=1.25',
        '--window-size=1920,1720',
        f'--screenshot={out_png}',
        f'file:///{html_path.replace(os.sep, "/")}'
    ]
    print('Running Chrome screenshot...')
    res = subprocess.run(cmd, capture_output=True, text=True)
    print('Chrome return code:', res.returncode)
    
    if os.path.exists(out_png):
        print(f'Rendered PNG successfully! Size: {os.path.getsize(out_png):,} bytes')
        # Copy to backend reports and public
        import shutil
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\backend\reports\proposed_methodology_resolvex.png')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\frontend\public\proposed_methodology_resolvex.png')
        
        # Also update the PPTX slide 4!
        import zipfile
        pptx_path = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation.pptx'
        temp_zip = pptx_path + '.tmp'
        with zipfile.ZipFile(pptx_path, 'r') as zin, zipfile.ZipFile(temp_zip, 'w') as zout:
            for item in zin.infolist():
                if item.filename == 'ppt/media/image-4-1.png':
                    with open(out_png, 'rb') as f_img:
                        zout.writestr(item, f_img.read())
                else:
                    zout.writestr(item, zin.read(item.filename))
        if os.path.exists(pptx_path):
            os.remove(pptx_path)
        os.rename(temp_zip, pptx_path)
        print('Updated Slide 4 in ResolveX_Project_Presentation.pptx with new diagram!')

if __name__ == '__main__':
    main()
