import os
import subprocess
import shutil

def build_simple_block_diagram():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" style="background:#ffffff; font-family:'Segoe UI', Arial, sans-serif;">
  <defs>
    <filter id="shadow" x="-3%" y="-5%" width="106%" height="112%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000000" flood-opacity="0.10"/>
    </filter>

    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020617"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>

    <marker id="arrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f172a" />
    </marker>
  </defs>

  <!-- ========================================== -->
  <!-- TITLE BANNER                               -->
  <!-- ========================================== -->
  <g transform="translate(260, 20)" filter="url(#shadow)">
    <rect width="1400" height="80" rx="40" fill="url(#headerGrad)" stroke="#38bdf8" stroke-width="3"/>
    <text x="700" y="42" fill="#ffffff" font-size="28" font-weight="900" font-family="Georgia, serif" text-anchor="middle" letter-spacing="1">SYSTEM ARCHITECTURE BLOCK DIAGRAM</text>
    <text x="700" y="68" fill="#38bdf8" font-size="18" font-weight="800" text-anchor="middle">ResolveX – High-Level Subsystems &amp; Module Interfaces</text>
  </g>

  <!-- ========================================== -->
  <!-- BLOCK 1: CLIENT PRESENTATION TIER          -->
  <!-- ========================================== -->
  <g transform="translate(160, 125)" filter="url(#shadow)">
    <rect width="1600" height="115" rx="16" fill="#f0f9ff" stroke="#0284c7" stroke-width="3.5"/>
    <rect x="25" y="16" width="55" height="55" rx="12" fill="#0284c7"/>
    <text x="52" y="52" fill="#ffffff" font-size="26" text-anchor="middle">💻</text>
    <text x="95" y="42" fill="#0c4a6e" font-size="22" font-weight="900">1. Client Presentation Layer (React 19 SPA)</text>
    <text x="95" y="66" fill="#0f172a" font-size="15" font-weight="700">Single Page Application built with React 19, Vite HMR, and Tailwind CSS</text>
    
    <g transform="translate(95, 75)">
      <rect width="450" height="28" rx="6" fill="#ffffff" stroke="#0284c7" stroke-width="1.5"/>
      <text x="225" y="19" fill="#0369a1" font-size="13" font-weight="900" text-anchor="middle">💬 Conversational Workspace (Chat.jsx)</text>
    </g>
    <g transform="translate(565, 75)">
      <rect width="450" height="28" rx="6" fill="#ffffff" stroke="#0284c7" stroke-width="1.5"/>
      <text x="225" y="19" fill="#0369a1" font-size="13" font-weight="900" text-anchor="middle">📊 Department Dashboards &amp; Metrics</text>
    </g>
    <g transform="translate(1035, 75)">
      <rect width="470" height="28" rx="6" fill="#ffffff" stroke="#0284c7" stroke-width="1.5"/>
      <text x="235" y="19" fill="#0369a1" font-size="13" font-weight="900" text-anchor="middle">🛑 Approvals Hub &amp; Live WebSocket Client</text>
    </g>
  </g>

  <!-- Arrow down -->
  <line x1="960" y1="240" x2="960" y2="265" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- BLOCK 2: API GATEWAY & SECURITY LAYER      -->
  <!-- ========================================== -->
  <g transform="translate(160, 270)" filter="url(#shadow)">
    <rect width="1600" height="115" rx="16" fill="#e0f2fe" stroke="#0369a1" stroke-width="3.5"/>
    <rect x="25" y="16" width="55" height="55" rx="12" fill="#0369a1"/>
    <text x="52" y="52" fill="#ffffff" font-size="26" text-anchor="middle">🔒</text>
    <text x="95" y="42" fill="#082f49" font-size="22" font-weight="900">2. API Gateway &amp; Security Layer (FastAPI ASGI)</text>
    <text x="95" y="66" fill="#0f172a" font-size="15" font-weight="700">Async backend service running on Python 3.10 and Uvicorn server</text>
    
    <g transform="translate(95, 75)">
      <rect width="450" height="28" rx="6" fill="#ffffff" stroke="#0369a1" stroke-width="1.5"/>
      <text x="225" y="19" fill="#075985" font-size="13" font-weight="900" text-anchor="middle">🔑 JWT Bearer Authentication (auth.py)</text>
    </g>
    <g transform="translate(565, 75)">
      <rect width="450" height="28" rx="6" fill="#ffffff" stroke="#0369a1" stroke-width="1.5"/>
      <text x="225" y="19" fill="#075985" font-size="13" font-weight="900" text-anchor="middle">🛡️ Role-Based Access Control (5 Roles)</text>
    </g>
    <g transform="translate(1035, 75)">
      <rect width="470" height="28" rx="6" fill="#ffffff" stroke="#0369a1" stroke-width="1.5"/>
      <text x="235" y="19" fill="#075985" font-size="13" font-weight="900" text-anchor="middle">⚡ WebSocket Streaming Manager (/ws/chat)</text>
    </g>
  </g>

  <!-- Arrow down -->
  <line x1="960" y1="385" x2="960" y2="410" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- BLOCK 3: MULTI-AGENT ORCHESTRATION LAYER   -->
  <!-- ========================================== -->
  <g transform="translate(160, 415)" filter="url(#shadow)">
    <rect width="1600" height="205" rx="16" fill="#ede9fe" stroke="#6d28d9" stroke-width="3.5"/>
    <rect x="25" y="16" width="55" height="55" rx="12" fill="#6d28d9"/>
    <text x="52" y="52" fill="#ffffff" font-size="26" text-anchor="middle">🤖</text>
    <text x="95" y="42" fill="#3b0764" font-size="22" font-weight="900">3. Multi-Agent Orchestration Layer (LangGraph StateGraph)</text>
    <text x="95" y="66" fill="#0f172a" font-size="15" font-weight="700">Supervisor Agent evaluates intent, validates RBAC matrix, and routes state to domain specialists</text>

    <!-- 3 Specialist Boxes Inside -->
    <g transform="translate(25, 80)">
      <rect width="490" height="105" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
      <text x="20" y="32" fill="#064e3b" font-size="18" font-weight="900">👥 HR Specialist Agent</text>
      <text x="20" y="56" fill="#0f172a" font-size="13" font-weight="700">• Tools: apply_leave_request, check_balance</text>
      <text x="20" y="78" fill="#0f172a" font-size="13" font-weight="700">• RAG: query_hr_policy (FastEmbed + Qdrant)</text>
      <text x="20" y="96" fill="#15803d" font-size="12" font-weight="900">Automated leave deductions &amp; policy answers</text>
    </g>

    <g transform="translate(555, 80)">
      <rect width="490" height="105" rx="12" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>
      <text x="20" y="32" fill="#1e3a8a" font-size="18" font-weight="900">📈 Sales Specialist Agent</text>
      <text x="20" y="56" fill="#0f172a" font-size="13" font-weight="700">• Tools: create_sales_order, get_sales_revenue</text>
      <text x="20" y="78" fill="#0f172a" font-size="13" font-weight="700">• RAG: query_sales_playbook (Pricing tiers)</text>
      <text x="20" y="96" fill="#1d4ed8" font-size="12" font-weight="900">Deterministic SQL: Live $26,550 revenue calculation</text>
    </g>

    <g transform="translate(1085, 80)">
      <rect width="490" height="105" rx="12" fill="#fce7f3" stroke="#be185d" stroke-width="2.5"/>
      <text x="20" y="32" fill="#831843" font-size="18" font-weight="900">🎧 Support Specialist Agent</text>
      <text x="20" y="56" fill="#0f172a" font-size="13" font-weight="700">• Tools: create_support_ticket, get_ticket_status</text>
      <text x="20" y="78" fill="#0f172a" font-size="13" font-weight="700">• RAG: query_support_sop (Troubleshooting)</text>
      <text x="20" y="96" fill="#be185d" font-size="12" font-weight="900">Automated ticket triage &amp; human escalation</text>
    </g>
  </g>

  <!-- 2 Parallel Arrows down -->
  <line x1="560" y1="620" x2="560" y2="650" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>
  <line x1="1360" y1="620" x2="1360" y2="650" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- BLOCKS 4 & 5: AI & DUAL PERSISTENCE        -->
  <!-- ========================================== -->
  <!-- Block 4: AI & Reasoning Tier (Left) -->
  <g transform="translate(160, 655)" filter="url(#shadow)">
    <rect width="780" height="200" rx="16" fill="#fef08a" stroke="#ca8a04" stroke-width="3.5"/>
    <rect x="25" y="16" width="50" height="50" rx="10" fill="#a16207"/>
    <text x="50" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🧠</text>
    <text x="90" y="38" fill="#713f12" font-size="21" font-weight="900">4. AI Reasoning &amp; Embeddings Tier</text>
    <text x="90" y="58" fill="#0f172a" font-size="13" font-weight="700">Groq Cloud API • FastEmbed • LangChain Core</text>

    <g transform="translate(25, 75)">
      <rect width="730" height="34" rx="6" fill="#ffffff" stroke="#ca8a04" stroke-width="1.5"/>
      <text x="15" y="22" fill="#854d0e" font-size="13" font-weight="900">• Groq LLM Inference:</text>
      <text x="180" y="22" fill="#0f172a" font-size="13" font-weight="700">Qwen-2.5-32B &amp; Llama-3-70B for high-speed reasoning</text>
    </g>
    <g transform="translate(25, 115)">
      <rect width="730" height="34" rx="6" fill="#ffffff" stroke="#ca8a04" stroke-width="1.5"/>
      <text x="15" y="22" fill="#854d0e" font-size="13" font-weight="900">• FastEmbed Vectorizer:</text>
      <text x="180" y="22" fill="#0f172a" font-size="13" font-weight="700">BAAI/bge-small-en-v1.5 local 384-dimensional embeddings</text>
    </g>
    <g transform="translate(25, 155)">
      <rect width="730" height="34" rx="6" fill="#ffffff" stroke="#ca8a04" stroke-width="1.5"/>
      <text x="15" y="22" fill="#854d0e" font-size="13" font-weight="900">• ReAct Grounding Loop:</text>
      <text x="180" y="22" fill="#0f172a" font-size="13" font-weight="700">Zero-hallucination answers backed by live SQL records &amp; RAG</text>
    </g>
  </g>

  <!-- Block 5: Dual Persistence Tier (Right) -->
  <g transform="translate(980, 655)" filter="url(#shadow)">
    <rect width="780" height="200" rx="16" fill="#ffedd5" stroke="#ea580c" stroke-width="3.5"/>
    <rect x="25" y="16" width="50" height="50" rx="10" fill="#c2410c"/>
    <text x="50" y="48" fill="#ffffff" font-size="24" text-anchor="middle">🗄️</text>
    <text x="90" y="38" fill="#7c2d12" font-size="21" font-weight="900">5. Dual Data Persistence Tier</text>
    <text x="90" y="58" fill="#0f172a" font-size="13" font-weight="700">Relational SQL Database + Dense Vector Store</text>

    <g transform="translate(25, 75)">
      <rect width="730" height="34" rx="6" fill="#ffffff" stroke="#ea580c" stroke-width="1.5"/>
      <text x="15" y="22" fill="#9a3412" font-size="13" font-weight="900">• PostgreSQL / SQLite:</text>
      <text x="180" y="22" fill="#0f172a" font-size="13" font-weight="700">SQLAlchemy ORM (Employees, Orders, Tickets, Approvals, Audit)</text>
    </g>
    <g transform="translate(25, 115)">
      <rect width="730" height="34" rx="6" fill="#ffffff" stroke="#ea580c" stroke-width="1.5"/>
      <text x="15" y="22" fill="#9a3412" font-size="13" font-weight="900">• Qdrant Vector DB:</text>
      <text x="180" y="22" fill="#0f172a" font-size="13" font-weight="700">'enterprise_docs' collection (HR policies, sales playbook, SOPs)</text>
    </g>
    <g transform="translate(25, 155)">
      <rect width="730" height="34" rx="6" fill="#ffffff" stroke="#ea580c" stroke-width="1.5"/>
      <text x="15" y="22" fill="#9a3412" font-size="13" font-weight="900">• ACID Compliance:</text>
      <text x="180" y="22" fill="#0f172a" font-size="13" font-weight="700">Transactional guarantees, automatic rollback, and audit integrity</text>
    </g>
  </g>

  <!-- Convergence to Tier 6 -->
  <line x1="560" y1="855" x2="800" y2="880" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="1360" y1="855" x2="1120" y2="880" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- BLOCK 6: SAFETY, GOVERNANCE & DELIVERY     -->
  <!-- ========================================== -->
  <g transform="translate(160, 885)" filter="url(#shadow)">
    <rect width="1600" height="135" rx="16" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <rect x="25" y="16" width="55" height="55" rx="12" fill="#15803d"/>
    <text x="52" y="52" fill="#ffffff" font-size="26" text-anchor="middle">🛡️</text>
    <text x="95" y="40" fill="#064e3b" font-size="22" font-weight="900">6. Safety, Governance &amp; Multi-Channel Delivery</text>
    <text x="95" y="64" fill="#0f172a" font-size="15" font-weight="700">Enterprise security validation, human oversight, tamper-evident audit ledger, and reports</text>

    <g transform="translate(95, 75)">
      <rect width="470" height="42" rx="8" fill="#ffffff" stroke="#e11d48" stroke-width="2"/>
      <text x="15" y="26" fill="#9f1239" font-size="14" font-weight="900">🛑 Human-in-the-Loop (HITL):</text>
      <text x="235" y="26" fill="#0f172a" font-size="13" font-weight="700">Approvals Hub (Leave &gt; 3d, Order &gt; $1k)</text>
    </g>
    <g transform="translate(585, 75)">
      <rect width="470" height="42" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="2"/>
      <text x="15" y="26" fill="#065f46" font-size="14" font-weight="900">📝 Tamper-Evident Audit:</text>
      <text x="215" y="26" fill="#0f172a" font-size="13" font-weight="700">audit_logs table forensically records all calls</text>
    </g>
    <g transform="translate(1075, 75)">
      <rect width="470" height="42" rx="8" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="15" y="26" fill="#0369a1" font-size="14" font-weight="900">📑 Automated Reports:</text>
      <text x="180" y="26" fill="#0f172a" font-size="13" font-weight="700">ReportLab PDF &amp; OpenPyXL Excel downloads</text>
    </g>
  </g>

</svg>'''
    return svg

def main():
    svg_data = build_simple_block_diagram()
    
    # Save SVG
    svg_path = r'C:\Users\HP\Downloads\frontend\system_block_diagram_simple.svg'
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print('Wrote simple block diagram SVG:', svg_path)

    # HTML wrapper for Chrome rendering
    html_path = r'C:\Users\HP\Downloads\frontend\backend\reports\simple_block_render.html'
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

    # Render PNG
    chrome_path = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
    out_png = r'C:\Users\HP\Downloads\frontend\system_block_diagram_simple.png'
    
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
    print('Chrome code:', res.returncode)
    
    if os.path.exists(out_png):
        print(f'Rendered Simple Block Diagram PNG! Size: {os.path.getsize(out_png):,} bytes')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\backend\reports\system_block_diagram_simple.png')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\frontend\public\system_block_diagram_simple.png')
        shutil.copy(out_png, r'C:\Users\HP\.gemini\antigravity\brain\101d6728-81d2-4307-bd44-5a99d3d170a0\system_block_diagram_simple.png')

if __name__ == '__main__':
    main()
