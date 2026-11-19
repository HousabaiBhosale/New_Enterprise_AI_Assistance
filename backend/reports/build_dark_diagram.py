import os
import subprocess
import shutil
import zipfile

def create_high_contrast_svg():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1760" width="1920" height="1760" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <!-- Heavy Drop Shadow for Projection -->
    <filter id="boldShadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#000000" flood-opacity="0.12"/>
    </filter>

    <!-- Header Gradient: Deep Navy -->
    <linearGradient id="headerDark" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020617"/>
      <stop offset="50%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>

    <!-- Large Prominent Markers -->
    <marker id="arrowDark" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 1 L 12 6 L 0 11 z" fill="#0f172a" />
    </marker>
    <marker id="arrowGreen" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 1 L 12 6 L 0 11 z" fill="#047857" />
    </marker>
    <marker id="arrowRed" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 1 L 12 6 L 0 11 z" fill="#b91c1c" />
    </marker>
    <marker id="arrowBlue" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 1 L 12 6 L 0 11 z" fill="#1d4ed8" />
    </marker>
    <marker id="arrowDashed" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
      <path d="M 0 1 L 12 6 L 0 11 z" fill="#475569" />
    </marker>
  </defs>

  <!-- ============================================================== -->
  <!-- 1. TOP HEADER BANNER (DEEP NAVY, BOLD & LARGE)                -->
  <!-- ============================================================== -->
  <g transform="translate(260, 20)" filter="url(#boldShadow)">
    <rect width="1400" height="105" rx="52" fill="url(#headerDark)" stroke="#38bdf8" stroke-width="3"/>
    <text x="700" y="48" fill="#ffffff" font-size="34" font-weight="900" font-family="Georgia, serif" text-anchor="middle" letter-spacing="1">PROPOSED METHODOLOGY</text>
    <text x="700" y="84" fill="#38bdf8" font-size="22" font-weight="800" text-anchor="middle" letter-spacing="0.5">ResolveX – Multi-Agent Enterprise AI Assistant with LangGraph, RAG &amp; HITL</text>
  </g>

  <!-- ============================================================== -->
  <!-- 2. TIER 1: KNOWLEDGE INGESTION & VECTOR DATABASE               -->
  <!-- ============================================================== -->
  <!-- Left Box: Enterprise Documents -->
  <g transform="translate(60, 150)" filter="url(#boldShadow)">
    <rect width="540" height="145" rx="16" fill="#f3e8ff" stroke="#7e22ce" stroke-width="3.5"/>
    <text x="270" y="34" fill="#3b0764" font-size="21" font-weight="900" text-anchor="middle">Enterprise Knowledge Documents</text>
    <!-- Document Badges -->
    <g transform="translate(18, 48)">
      <rect width="120" height="38" rx="8" fill="#ffffff" stroke="#9333ea" stroke-width="2.5"/>
      <text x="60" y="25" fill="#581c87" font-size="14" font-weight="800" text-anchor="middle">hr_policy.md</text>
    </g>
    <g transform="translate(145, 48)">
      <rect width="140" height="38" rx="8" fill="#ffffff" stroke="#9333ea" stroke-width="2.5"/>
      <text x="70" y="25" fill="#581c87" font-size="14" font-weight="800" text-anchor="middle">sales_playbook.md</text>
    </g>
    <g transform="translate(292, 48)">
      <rect width="125" height="38" rx="8" fill="#ffffff" stroke="#9333ea" stroke-width="2.5"/>
      <text x="62" y="25" fill="#581c87" font-size="14" font-weight="800" text-anchor="middle">support_sop.md</text>
    </g>
    <g transform="translate(424, 48)">
      <rect width="100" height="38" rx="8" fill="#ffffff" stroke="#9333ea" stroke-width="2.5"/>
      <text x="50" y="25" fill="#581c87" font-size="14" font-weight="800" text-anchor="middle">security.md</text>
    </g>
    <text x="270" y="122" fill="#0f172a" font-size="16" font-weight="800" text-anchor="middle">HR Policies | Pricing &amp; Discounts | Support SOPs | Security Access</text>
  </g>

  <!-- Arrow 1: Docs -> Processing -->
  <line x1="600" y1="222" x2="675" y2="222" stroke="#0f172a" stroke-width="4" marker-end="url(#arrowDark)"/>

  <!-- Middle Box: Document Processing -->
  <g transform="translate(680, 150)" filter="url(#boldShadow)">
    <rect width="560" height="145" rx="16" fill="#e0f2fe" stroke="#0284c7" stroke-width="3.5"/>
    <text x="280" y="34" fill="#0c4a6e" font-size="21" font-weight="900" text-anchor="middle">Document Ingestion &amp; Embeddings</text>
    <!-- Chunking -->
    <g transform="translate(25, 48)">
      <rect width="235" height="74" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2.5"/>
      <text x="117" y="32" fill="#0369a1" font-size="17" font-weight="900" text-anchor="middle">Recursive Chunking</text>
      <text x="117" y="56" fill="#0f172a" font-size="14" font-weight="700" text-anchor="middle">500 Chars | 50 Overlap</text>
    </g>
    <!-- Internal arrow -->
    <line x1="265" y1="85" x2="295" y2="85" stroke="#0284c7" stroke-width="3" marker-end="url(#arrowDark)"/>
    <!-- FastEmbed -->
    <g transform="translate(300, 48)">
      <rect width="235" height="74" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2.5"/>
      <text x="117" y="32" fill="#0369a1" font-size="17" font-weight="900" text-anchor="middle">FastEmbed (BGE-Small)</text>
      <text x="117" y="56" fill="#0f172a" font-size="14" font-weight="700" text-anchor="middle">Dense 384-dim Vectors</text>
    </g>
  </g>

  <!-- Arrow 2: Processing -> Qdrant -->
  <line x1="1240" y1="222" x2="1315" y2="222" stroke="#0f172a" stroke-width="4" marker-end="url(#arrowDark)"/>

  <!-- Right Box: Qdrant Vector DB -->
  <g transform="translate(1320, 150)" filter="url(#boldShadow)">
    <rect width="540" height="145" rx="16" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <text x="270" y="34" fill="#064e3b" font-size="21" font-weight="900" text-anchor="middle">Qdrant Vector Database</text>
    <g transform="translate(125, 48)">
      <rect width="290" height="46" rx="10" fill="#ffffff" stroke="#16a34a" stroke-width="2.5"/>
      <circle cx="30" cy="23" r="14" fill="#dc2626"/>
      <circle cx="24" cy="20" r="9" fill="#2563eb"/>
      <text x="160" y="30" fill="#0f172a" font-size="22" font-weight="900" text-anchor="middle">qdrant</text>
    </g>
    <text x="270" y="125" fill="#064e3b" font-size="15" font-weight="800" text-anchor="middle">Collection: 'enterprise_docs' (Metadata Filtered)</text>
  </g>

  <!-- ============================================================== -->
  <!-- 3. TIER 2: STRUCTURED DATABASE                                 -->
  <!-- ============================================================== -->
  <g transform="translate(60, 315)" filter="url(#boldShadow)">
    <rect width="1800" height="105" rx="16" fill="#ffedd5" stroke="#ea580c" stroke-width="3.5"/>
    <rect x="25" y="22" width="60" height="60" rx="12" fill="#c2410c"/>
    <text x="55" y="60" fill="#ffffff" font-size="28" font-weight="bold" text-anchor="middle">🗄️</text>
    <text x="100" y="44" fill="#7c2d12" font-size="22" font-weight="900">PostgreSQL / SQLite Database (SQLAlchemy ORM)</text>
    <text x="100" y="74" fill="#0f172a" font-size="16" font-weight="800">Transactional Schemas: Employees | Leave Requests | Customers | Products | Orders | Tickets | Approvals | Audit Logs</text>
    
    <!-- Table count badges -->
    <g transform="translate(1120, 32)">
      <rect width="150" height="42" rx="8" fill="#ffffff" stroke="#ea580c" stroke-width="2.5"/>
      <text x="75" y="27" fill="#9a3412" font-size="15" font-weight="900" text-anchor="middle">👥 8 Employees</text>
    </g>
    <g transform="translate(1285, 32)">
      <rect width="150" height="42" rx="8" fill="#ffffff" stroke="#ea580c" stroke-width="2.5"/>
      <text x="75" y="27" fill="#9a3412" font-size="15" font-weight="900" text-anchor="middle">📦 26 Orders</text>
    </g>
    <g transform="translate(1450, 32)">
      <rect width="150" height="42" rx="8" fill="#ffffff" stroke="#ea580c" stroke-width="2.5"/>
      <text x="75" y="27" fill="#9a3412" font-size="15" font-weight="900" text-anchor="middle">🎫 14 Tickets</text>
    </g>
    <g transform="translate(1615, 32)">
      <rect width="165" height="42" rx="8" fill="#ffffff" stroke="#ea580c" stroke-width="2.5"/>
      <text x="82" y="27" fill="#9a3412" font-size="14" font-weight="900" text-anchor="middle">🛑 Approvals Queue</text>
    </g>
  </g>

  <!-- ============================================================== -->
  <!-- 4. TIER 3: AUTHENTICATION & ACCESS CONTROL                     -->
  <!-- ============================================================== -->
  <g transform="translate(60, 440)" filter="url(#boldShadow)">
    <rect width="1800" height="95" rx="16" fill="#e0f2fe" stroke="#0284c7" stroke-width="3.5"/>
    <rect x="25" y="18" width="60" height="60" rx="12" fill="#0284c7"/>
    <text x="55" y="56" fill="#ffffff" font-size="28" font-weight="bold" text-anchor="middle">🔒</text>
    <text x="100" y="42" fill="#0c4a6e" font-size="22" font-weight="900">Authentication &amp; Role-Based Access Control (FastAPI + JWT Bearer)</text>
    <text x="100" y="70" fill="#0f172a" font-size="16" font-weight="700">Validates user identity and token permissions from React 19 Frontend before routing to Coordinator</text>
    <!-- Role Badges -->
    <g transform="translate(1160, 26)">
      <rect width="115" height="42" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>
      <text x="57" y="27" fill="#1e3a8a" font-size="14" font-weight="900" text-anchor="middle">ADMIN</text>
    </g>
    <g transform="translate(1290, 26)">
      <rect width="105" height="42" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
      <text x="52" y="27" fill="#064e3b" font-size="14" font-weight="900" text-anchor="middle">HR</text>
    </g>
    <g transform="translate(1410, 26)">
      <rect width="115" height="42" rx="8" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>
      <text x="57" y="27" fill="#0369a1" font-size="14" font-weight="900" text-anchor="middle">SALES</text>
    </g>
    <g transform="translate(1540, 26)">
      <rect width="125" height="42" rx="8" fill="#fce7f3" stroke="#be185d" stroke-width="2.5"/>
      <text x="62" y="27" fill="#831843" font-size="14" font-weight="900" text-anchor="middle">SUPPORT</text>
    </g>
    <g transform="translate(1680, 26)">
      <rect width="100" height="42" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="2.5"/>
      <text x="50" y="27" fill="#0f172a" font-size="13" font-weight="900" text-anchor="middle">EMPLOYEE</text>
    </g>
  </g>

  <!-- Arrow: Auth -> Coordinator -->
  <line x1="960" y1="535" x2="960" y2="560" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrowDark)"/>

  <!-- ============================================================== -->
  <!-- 5. TIER 4: COORDINATOR / SUPERVISOR AGENT                      -->
  <!-- ============================================================== -->
  <g transform="translate(60, 565)" filter="url(#boldShadow)">
    <rect width="1800" height="95" rx="16" fill="#ede9fe" stroke="#6d28d9" stroke-width="3.5"/>
    <rect x="25" y="18" width="60" height="60" rx="12" fill="#6d28d9"/>
    <text x="55" y="56" fill="#ffffff" font-size="28" font-weight="bold" text-anchor="middle">🤖</text>
    <text x="100" y="42" fill="#3b0764" font-size="22" font-weight="900">Coordinator / Supervisor Agent (LangGraph StateGraph Routing)</text>
    <text x="100" y="72" fill="#0f172a" font-size="16" font-weight="800">Analyzes user intent, checks RBAC privileges, and routes execution state to domain specialists</text>
    <!-- Badge -->
    <g transform="translate(1530, 26)">
      <rect width="245" height="44" rx="8" fill="#ffffff" stroke="#7c3aed" stroke-width="2.5"/>
      <text x="122" y="28" fill="#4c1d95" font-size="16" font-weight="900" text-anchor="middle">⚡ LangGraph StateGraph</text>
    </g>
  </g>

  <!-- 3 Routing Arrows -->
  <line x1="360" y1="660" x2="360" y2="695" stroke="#059669" stroke-width="4" marker-end="url(#arrowGreen)"/>
  <line x1="960" y1="660" x2="960" y2="695" stroke="#1d4ed8" stroke-width="4" marker-end="url(#arrowBlue)"/>
  <line x1="1560" y1="660" x2="1560" y2="695" stroke="#b91c1c" stroke-width="4" marker-end="url(#arrowRed)"/>

  <!-- ============================================================== -->
  <!-- 6. TIER 5: SPECIALIST DOMAIN AGENTS                            -->
  <!-- ============================================================== -->
  <!-- HR Agent -->
  <g transform="translate(60, 700)" filter="url(#boldShadow)">
    <rect width="570" height="150" rx="16" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <circle cx="45" cy="40" r="22" fill="#15803d"/>
    <text x="45" y="49" fill="#ffffff" font-size="22" text-anchor="middle">👥</text>
    <text x="78" y="38" fill="#064e3b" font-size="20" font-weight="900">HR Specialist Agent (ReAct)</text>
    <text x="78" y="60" fill="#0f172a" font-size="14" font-weight="800">Active Node: 'hr_agent' | Target: HR &amp; Employee</text>
    <rect x="20" y="74" width="530" height="60" rx="10" fill="#ffffff" stroke="#16a34a" stroke-width="2.5"/>
    <text x="285" y="98" fill="#064e3b" font-size="15" font-weight="900" text-anchor="middle">Tools: apply_leave_request | check_leave_balance | get_history</text>
    <text x="285" y="122" fill="#0f172a" font-size="14" font-weight="700" text-anchor="middle">RAG: query_hr_policy (Qdrant) | Report Generation (PDF/Excel)</text>
  </g>

  <!-- Sales Agent -->
  <g transform="translate(675, 700)" filter="url(#boldShadow)">
    <rect width="570" height="150" rx="16" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3.5"/>
    <circle cx="45" cy="40" r="22" fill="#1d4ed8"/>
    <text x="45" y="49" fill="#ffffff" font-size="22" text-anchor="middle">📈</text>
    <text x="78" y="38" fill="#1e3a8a" font-size="20" font-weight="900">Sales Specialist Agent (ReAct)</text>
    <text x="78" y="60" fill="#0f172a" font-size="14" font-weight="800">Active Node: 'sales_agent' | Target: Sales &amp; Admin</text>
    <rect x="20" y="74" width="530" height="60" rx="10" fill="#ffffff" stroke="#2563eb" stroke-width="2.5"/>
    <text x="285" y="98" fill="#1e40af" font-size="15" font-weight="900" text-anchor="middle">Tools: create_sales_order | get_sales_revenue | get_orders</text>
    <text x="285" y="122" fill="#0f172a" font-size="14" font-weight="700" text-anchor="middle">RAG: query_sales_playbook (Qdrant) | Report Generation (PDF/Excel)</text>
  </g>

  <!-- Support Agent -->
  <g transform="translate(1290, 700)" filter="url(#boldShadow)">
    <rect width="570" height="150" rx="16" fill="#fce7f3" stroke="#be185d" stroke-width="3.5"/>
    <circle cx="45" cy="40" r="22" fill="#be185d"/>
    <text x="45" y="49" fill="#ffffff" font-size="22" text-anchor="middle">🎧</text>
    <text x="78" y="38" fill="#831843" font-size="20" font-weight="900">Support Specialist Agent (ReAct)</text>
    <text x="78" y="60" fill="#0f172a" font-size="14" font-weight="800">Active Node: 'support_agent' | Target: Support &amp; Admin</text>
    <rect x="20" y="74" width="530" height="60" rx="10" fill="#ffffff" stroke="#db2777" stroke-width="2.5"/>
    <text x="285" y="98" fill="#9d174d" font-size="15" font-weight="900" text-anchor="middle">Tools: create_support_ticket | get_ticket_status | escalate_ticket</text>
    <text x="285" y="122" fill="#0f172a" font-size="14" font-weight="700" text-anchor="middle">RAG: query_support_sop (Qdrant) | Report Generation (PDF/Excel)</text>
  </g>

  <!-- Convergence to LLM Reasoning -->
  <line x1="345" y1="850" x2="780" y2="885" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrowDark)"/>
  <line x1="960" y1="850" x2="960" y2="885" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrowDark)"/>
  <line x1="1575" y1="850" x2="1140" y2="885" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrowDark)"/>

  <!-- ============================================================== -->
  <!-- 7. TIER 6: LLM REASONING ENGINE                                -->
  <!-- ============================================================== -->
  <g transform="translate(60, 890)" filter="url(#boldShadow)">
    <rect width="1800" height="95" rx="16" fill="#fef08a" stroke="#ca8a04" stroke-width="3.5"/>
    <rect x="25" y="18" width="60" height="60" rx="12" fill="#a16207"/>
    <text x="55" y="56" fill="#ffffff" font-size="28" font-weight="bold" text-anchor="middle">🧠</text>
    <text x="100" y="42" fill="#713f12" font-size="22" font-weight="900">LLM Reasoning Engine (Groq: Qwen-2.5-32B / Llama-3-70B)</text>
    <text x="100" y="72" fill="#0f172a" font-size="16" font-weight="800">Autonomous ReAct Loop: Interleaves intent reasoning with deterministic tool calls; grounded in Qdrant &amp; SQL</text>
    <g transform="translate(1380, 26)">
      <rect width="395" height="44" rx="8" fill="#ffffff" stroke="#a16207" stroke-width="2.5"/>
      <text x="197" y="28" fill="#713f12" font-size="16" font-weight="900" text-anchor="middle">🎯 Grounded: Zero-Hallucination SQL / RAG</text>
    </g>
  </g>

  <!-- Arrow: Reasoning -> Controlled Tools -->
  <line x1="960" y1="985" x2="960" y2="1015" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrowDark)"/>

  <!-- ============================================================== -->
  <!-- 8. TIER 7: CONTROLLED DETERMINISTIC TOOLS & APIS               -->
  <!-- ============================================================== -->
  <g transform="translate(60, 1020)" filter="url(#boldShadow)">
    <rect width="1800" height="175" rx="16" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <text x="900" y="34" fill="#064e3b" font-size="22" font-weight="900" text-anchor="middle">Controlled Deterministic Enterprise Tools &amp; APIs</text>
    
    <!-- Tool 1: Leave Management -->
    <g transform="translate(30, 52)">
      <rect width="325" height="102" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.5"/>
      <text x="35" y="55" font-size="32" text-anchor="middle">📄</text>
      <text x="70" y="36" fill="#064e3b" font-size="18" font-weight="900">Leave Application</text>
      <text x="70" y="60" fill="#0f172a" font-size="14" font-weight="800">apply_leave_request()</text>
      <text x="70" y="82" fill="#475569" font-size="13" font-weight="700">check_leave_balance()</text>
    </g>

    <!-- Tool 2: Order Placement -->
    <g transform="translate(385, 52)">
      <rect width="325" height="102" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.5"/>
      <text x="35" y="55" font-size="32" text-anchor="middle">🛒</text>
      <text x="70" y="36" fill="#064e3b" font-size="18" font-weight="900">Order Placement</text>
      <text x="70" y="60" fill="#0f172a" font-size="14" font-weight="800">create_sales_order()</text>
      <text x="70" y="82" fill="#475569" font-size="13" font-weight="700">get_customer_orders()</text>
    </g>

    <!-- Tool 3: Ticket Creation -->
    <g transform="translate(740, 52)">
      <rect width="325" height="102" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.5"/>
      <text x="35" y="55" font-size="32" text-anchor="middle">🎫</text>
      <text x="70" y="36" fill="#064e3b" font-size="18" font-weight="900">Ticket Creation</text>
      <text x="70" y="60" fill="#0f172a" font-size="14" font-weight="800">create_support_ticket()</text>
      <text x="70" y="82" fill="#475569" font-size="13" font-weight="700">get_ticket_status()</text>
    </g>

    <!-- Tool 4: SQL Analytics -->
    <g transform="translate(1095, 52)">
      <rect width="325" height="102" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.5"/>
      <text x="35" y="55" font-size="32" text-anchor="middle">🗄️</text>
      <text x="70" y="36" fill="#064e3b" font-size="18" font-weight="900">Data Retrieval</text>
      <text x="70" y="60" fill="#0f172a" font-size="14" font-weight="800">get_sales_revenue()</text>
      <text x="70" y="82" fill="#475569" font-size="13" font-weight="700">SQL Aggregations</text>
    </g>

    <!-- Tool 5: Reports -->
    <g transform="translate(1450, 52)">
      <rect width="320" height="102" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.5"/>
      <text x="35" y="55" font-size="32" text-anchor="middle">📊</text>
      <text x="70" y="36" fill="#064e3b" font-size="18" font-weight="900">Report Generation</text>
      <text x="70" y="60" fill="#0f172a" font-size="14" font-weight="800">generate_pdf_report()</text>
      <text x="70" y="82" fill="#475569" font-size="13" font-weight="700">generate_excel_report()</text>
    </g>
  </g>

  <!-- Arrow: Tools -> Validation -->
  <line x1="960" y1="1195" x2="960" y2="1225" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrowDark)"/>

  <!-- ============================================================== -->
  <!-- 9. TIER 8: VALIDATION & HUMAN-IN-THE-LOOP (HITL) GATE          -->
  <!-- ============================================================== -->
  <!-- Left Box: Validate User Inputs -->
  <g transform="translate(60, 1230)" filter="url(#boldShadow)">
    <rect width="920" height="160" rx="16" fill="#ffe4e6" stroke="#e11d48" stroke-width="3.5"/>
    <rect x="25" y="20" width="55" height="55" rx="12" fill="#e11d48"/>
    <text x="52" y="56" fill="#ffffff" font-size="28" text-anchor="middle">🛡️</text>
    <text x="95" y="44" fill="#881337" font-size="21" font-weight="900">Validate User Inputs &amp; Safety Thresholds</text>
    <text x="95" y="68" fill="#0f172a" font-size="15" font-weight="800">Autonomous parameter checks before committing state changes to database</text>
    
    <!-- Threshold Cards -->
    <g transform="translate(25, 88)">
      <rect width="270" height="56" rx="8" fill="#ffffff" stroke="#e11d48" stroke-width="2.5"/>
      <text x="135" y="26" fill="#9f1239" font-size="15" font-weight="900" text-anchor="middle">HR: Leave Days ≤ 3</text>
      <text x="135" y="46" fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle">(&gt; 3 days requires approval)</text>
    </g>
    <g transform="translate(315, 88)">
      <rect width="270" height="56" rx="8" fill="#ffffff" stroke="#e11d48" stroke-width="2.5"/>
      <text x="135" y="26" fill="#9f1239" font-size="15" font-weight="900" text-anchor="middle">Sales: Order Value ≤ $1,000</text>
      <text x="135" y="46" fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle">(&gt; $1,000 requires Sales Director)</text>
    </g>
    <g transform="translate(605, 88)">
      <rect width="290" height="56" rx="8" fill="#ffffff" stroke="#e11d48" stroke-width="2.5"/>
      <text x="145" y="26" fill="#9f1239" font-size="15" font-weight="900" text-anchor="middle">Support: Standard Tickets</text>
      <text x="145" y="46" fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle">(Critical escalated to Tier-2)</text>
    </g>
  </g>

  <!-- Flow Arrow: If Safe -> Authorized -->
  <line x1="980" y1="1275" x2="1080" y2="1275" stroke="#047857" stroke-width="4.5" marker-end="url(#arrowGreen)"/>
  <text x="1030" y="1262" fill="#047857" font-size="14" font-weight="900" text-anchor="middle">Safe (≤ Max)</text>

  <!-- Box: Authorized -->
  <g transform="translate(1090, 1230)" filter="url(#boldShadow)">
    <rect width="770" height="72" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <circle cx="40" cy="36" r="18" fill="#15803d"/>
    <text x="40" y="44" fill="#ffffff" font-size="20" font-weight="900" text-anchor="middle">✓</text>
    <text x="75" y="34" fill="#064e3b" font-size="18" font-weight="900">Auto-Authorized &amp; Committed to SQL</text>
    <text x="75" y="58" fill="#0f172a" font-size="14" font-weight="700">Immediate transaction execution: Leave balance deducted, Order # created, or Ticket logged</text>
  </g>

  <!-- Flow Path: If High-Risk -> Approvals Hub -->
  <path d="M 520 1390 L 520 1410 L 1090 1410" fill="none" stroke="#ea580c" stroke-width="4" marker-end="url(#arrowDark)"/>
  <text x="800" y="1405" fill="#c2410c" font-size="14" font-weight="900" text-anchor="middle">High-Risk (&gt; Threshold): Pending Manager Authorization</text>

  <!-- Box: Human Review (Approvals Hub) -->
  <g transform="translate(1090, 1320)" filter="url(#boldShadow)">
    <rect width="770" height="72" rx="14" fill="#ffedd5" stroke="#ea580c" stroke-width="3.5"/>
    <circle cx="40" cy="36" r="18" fill="#ea580c"/>
    <text x="40" y="44" fill="#ffffff" font-size="20" font-weight="bold" text-anchor="middle">👤</text>
    <text x="75" y="32" fill="#7c2d12" font-size="18" font-weight="900">Human-in-the-Loop (HITL) Approvals Hub</text>
    <text x="75" y="56" fill="#0f172a" font-size="13" font-weight="800">Routed to Manager Dashboard: Approve (commits to SQL) OR Reject (cancels proposal)</text>
    <!-- Decision Buttons -->
    <g transform="translate(565, 16)">
      <rect width="90" height="40" rx="8" fill="#15803d"/>
      <text x="45" y="26" fill="#ffffff" font-size="14" font-weight="900" text-anchor="middle">Approve</text>
    </g>
    <g transform="translate(665, 16)">
      <rect width="90" height="40" rx="8" fill="#dc2626"/>
      <text x="45" y="26" fill="#ffffff" font-size="14" font-weight="900" text-anchor="middle">Reject</text>
    </g>
  </g>

  <!-- Feedback line if rejected -->
  <path d="M 1700 1392 L 1700 1435 L 60 1435" fill="none" stroke="#475569" stroke-width="2.5" stroke-dasharray="6 6"/>
  <text x="1560" y="1428" fill="#475569" font-size="13" font-weight="800">If Rejected: Proposal Cancelled &amp; Forensically Logged</text>

  <!-- Downward arrow to Outputs -->
  <line x1="960" y1="1435" x2="960" y2="1465" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrowDark)"/>

  <!-- ============================================================== -->
  <!-- 10. TIER 9: ENTERPRISE OUTPUTS & MULTI-CHANNEL DELIVERY        -->
  <!-- ============================================================== -->
  <!-- Output 1: Audit Logs -->
  <g transform="translate(60, 1470)" filter="url(#boldShadow)">
    <rect width="570" height="135" rx="16" fill="#e0f2fe" stroke="#0284c7" stroke-width="3.5"/>
    <circle cx="45" cy="40" r="22" fill="#0284c7"/>
    <text x="45" y="49" fill="#ffffff" font-size="22" text-anchor="middle">📝</text>
    <text x="80" y="42" fill="#0c4a6e" font-size="20" font-weight="900">Tamper-Evident Audit Ledger</text>
    <text x="80" y="68" fill="#0284c7" font-size="14" font-weight="800">Table: 'audit_logs' via SQLAlchemy ORM</text>
    <text x="80" y="92" fill="#0f172a" font-size="14" font-weight="800">Records: Timestamp | User ID | Agent | Action | Details</text>
    <text x="80" y="115" fill="#475569" font-size="13" font-weight="700">Governance &amp; Compliance: Complete operational forensic audit</text>
  </g>

  <!-- Output 2: Reports -->
  <g transform="translate(675, 1470)" filter="url(#boldShadow)">
    <rect width="570" height="135" rx="16" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <circle cx="45" cy="40" r="22" fill="#15803d"/>
    <text x="45" y="49" fill="#ffffff" font-size="22" text-anchor="middle">📑</text>
    <text x="80" y="42" fill="#064e3b" font-size="20" font-weight="900">Automated PDF &amp; Excel Reports</text>
    <text x="80" y="68" fill="#15803d" font-size="14" font-weight="800">Engines: ReportLab (PDF) &amp; OpenPyXL (Excel)</text>
    <text x="80" y="92" fill="#0f172a" font-size="14" font-weight="800">Types: HR Leave Ledger | Sales Revenue | Support SOPs</text>
    <text x="80" y="115" fill="#475569" font-size="13" font-weight="700">Direct HTTP download links provided inline in conversation</text>
  </g>

  <!-- Output 3: WebSockets -->
  <g transform="translate(1290, 1470)" filter="url(#boldShadow)">
    <rect width="570" height="135" rx="16" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3.5"/>
    <circle cx="45" cy="40" r="22" fill="#1d4ed8"/>
    <text x="45" y="49" fill="#ffffff" font-size="22" text-anchor="middle">⚡</text>
    <text x="80" y="42" fill="#1e3a8a" font-size="20" font-weight="900">Real-Time Streaming Updates</text>
    <text x="80" y="68" fill="#1d4ed8" font-size="14" font-weight="800">Protocol: FastAPI WebSockets (/ws/chat)</text>
    <text x="80" y="92" fill="#0f172a" font-size="14" font-weight="800">Streams: Active Node State | Routing Stepper | Tokens</text>
    <text x="80" y="115" fill="#475569" font-size="13" font-weight="700">Zero latency multi-agent progress visualizer in React UI</text>
  </g>

  <!-- Arrows to User Sink -->
  <line x1="345" y1="1605" x2="780" y2="1645" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrowDark)"/>
  <line x1="960" y1="1605" x2="960" y2="1645" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrowDark)"/>
  <line x1="1575" y1="1605" x2="1140" y2="1645" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrowDark)"/>

  <!-- ============================================================== -->
  <!-- 11. TIER 10: ENTERPRISE USER SINK (DEEP NAVY PILL)             -->
  <!-- ============================================================== -->
  <g transform="translate(460, 1650)" filter="url(#boldShadow)">
    <rect width="1000" height="95" rx="47" fill="url(#headerDark)" stroke="#38bdf8" stroke-width="3"/>
    <circle cx="65" cy="47" r="28" fill="#0284c7"/>
    <text x="65" y="57" fill="#ffffff" font-size="28" text-anchor="middle">👤</text>
    <text x="115" y="44" fill="#ffffff" font-size="24" font-weight="900">Enterprise User (React 19 Frontend Workspace)</text>
    <text x="115" y="74" fill="#38bdf8" font-size="16" font-weight="800">Conversational Response  •  Live SQL Ledger Update  •  Downloadable Reports</text>
  </g>

</svg>'''
    return svg

def main():
    svg_data = create_high_contrast_svg()
    
    # Save SVG
    svg_path = r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex_bold.svg'
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print('Wrote bold SVG:', svg_path)

    # HTML wrapper for Chrome rendering
    html_path = r'C:\Users\HP\Downloads\frontend\backend\reports\diagram_bold_render.html'
    html_content = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ background: #ffffff; display: flex; justify-content: center; align-items: center; width: 1920px; height: 1760px; overflow: hidden; }}
</style>
</head>
<body>
{svg_data}
</body>
</html>'''
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print('Wrote bold HTML:', html_path)

    # Render high-res PNG with Chrome
    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    out_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex_bold.png'
    
    cmd = [
        chrome_path,
        '--headless=new',
        '--no-sandbox',
        '--disable-gpu',
        '--disable-dev-shm-usage',
        '--window-size=1920,1760',
        f'--screenshot={out_png}',
        f'file:///{html_path.replace(os.sep, "/")}'
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print('Chrome code:', res.returncode)
    
    if os.path.exists(out_png):
        print(f'Rendered Bold PNG! Size: {os.path.getsize(out_png):,} bytes')
        # Copy to destinations
        targets = [
            r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex.png',
            r'C:\Users\HP\Downloads\frontend\proposed_methodology_diagram_corrected.png',
            r'C:\Users\HP\Downloads\frontend\backend\reports\proposed_methodology_resolvex.png',
            r'C:\Users\HP\Downloads\frontend\frontend\public\proposed_methodology_resolvex.png',
            r'C:\Users\HP\.gemini\antigravity\brain\101d6728-81d2-4307-bd44-5a99d3d170a0\proposed_methodology_resolvex_bold.png'
        ]
        for t in targets:
            shutil.copy(out_png, t)
            print('Copied to:', t)

        # Update PPTX Slide 4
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
        print('Updated Slide 4 in ResolveX_Project_Presentation.pptx with dark bold diagram!')

if __name__ == '__main__':
    main()
