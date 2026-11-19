import os
import subprocess
import shutil

def build_simple_methodology():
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
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#15803d" />
    </marker>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#b91c1c" />
    </marker>
  </defs>

  <!-- ========================================== -->
  <!-- TITLE BANNER                               -->
  <!-- ========================================== -->
  <g transform="translate(260, 20)" filter="url(#shadow)">
    <rect width="1400" height="80" rx="40" fill="url(#headerGrad)" stroke="#38bdf8" stroke-width="3"/>
    <text x="700" y="42" fill="#ffffff" font-size="28" font-weight="900" font-family="Georgia, serif" text-anchor="middle" letter-spacing="1">PROPOSED METHODOLOGY</text>
    <text x="700" y="68" fill="#38bdf8" font-size="18" font-weight="800" text-anchor="middle">ResolveX – Multi-Agent Enterprise Execution Flow</text>
  </g>

  <!-- ========================================== -->
  <!-- STEP 1: USER REQUEST & JWT AUTHENTICATION  -->
  <!-- ========================================== -->
  <g transform="translate(160, 125)" filter="url(#shadow)">
    <rect width="1600" height="95" rx="16" fill="#f0f9ff" stroke="#0284c7" stroke-width="3.5"/>
    <rect x="25" y="18" width="60" height="60" rx="12" fill="#0284c7"/>
    <text x="55" y="56" fill="#ffffff" font-size="28" text-anchor="middle">👤</text>
    <text x="105" y="44" fill="#0c4a6e" font-size="22" font-weight="900">Step 1: User Request &amp; Authentication (FastAPI + JWT)</text>
    <text x="105" y="72" fill="#0f172a" font-size="16" font-weight="700">User sends query from React 19 SPA → FastAPI validates JWT Token &amp; extracts role (Admin, HR, Sales, Support, Employee)</text>
    <g transform="translate(1360, 26)">
      <rect width="215" height="42" rx="8" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
      <text x="107" y="27" fill="#0369a1" font-size="14" font-weight="900" text-anchor="middle">🔒 RBAC Verified</text>
    </g>
  </g>

  <!-- Arrow down -->
  <line x1="960" y1="220" x2="960" y2="250" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- STEP 2: SUPERVISOR AGENT ROUTING           -->
  <!-- ========================================== -->
  <g transform="translate(160, 255)" filter="url(#shadow)">
    <rect width="1600" height="95" rx="16" fill="#ede9fe" stroke="#6d28d9" stroke-width="3.5"/>
    <rect x="25" y="18" width="60" height="60" rx="12" fill="#6d28d9"/>
    <text x="55" y="56" fill="#ffffff" font-size="28" text-anchor="middle">🤖</text>
    <text x="105" y="44" fill="#3b0764" font-size="22" font-weight="900">Step 2: Supervisor Agent Intent Routing (LangGraph StateGraph)</text>
    <text x="105" y="72" fill="#0f172a" font-size="16" font-weight="700">Analyzes query intent, verifies role permissions, and routes conversation state to the specialized domain agent</text>
    <g transform="translate(1330, 26)">
      <rect width="245" height="42" rx="8" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
      <text x="122" y="27" fill="#5b21b6" font-size="14" font-weight="900" text-anchor="middle">⚡ LangGraph StateGraph</text>
    </g>
  </g>

  <!-- 3 Arrows to 3 Agents -->
  <line x1="430" y1="350" x2="430" y2="380" stroke="#15803d" stroke-width="4" marker-end="url(#arrowGreen)"/>
  <line x1="960" y1="350" x2="960" y2="380" stroke="#0f172a" stroke-width="4" marker-end="url(#arrow)"/>
  <line x1="1490" y1="350" x2="1490" y2="380" stroke="#b91c1c" stroke-width="4" marker-end="url(#arrowRed)"/>

  <!-- ========================================== -->
  <!-- STEP 3: 3 DOMAIN SPECIALIST AGENTS         -->
  <!-- ========================================== -->
  <!-- HR Agent -->
  <g transform="translate(160, 385)" filter="url(#shadow)">
    <rect width="510" height="135" rx="16" fill="#dcfce7" stroke="#15803d" stroke-width="3.5"/>
    <circle cx="45" cy="38" r="20" fill="#15803d"/>
    <text x="45" y="46" fill="#ffffff" font-size="20" text-anchor="middle">👥</text>
    <text x="75" y="40" fill="#064e3b" font-size="20" font-weight="900">HR Specialist Agent</text>
    <text x="75" y="62" fill="#0f172a" font-size="13" font-weight="700">Leave Requests, Balances &amp; Workforce Rules</text>
    <rect x="20" y="74" width="470" height="45" rx="8" fill="#ffffff" stroke="#16a34a" stroke-width="2"/>
    <text x="235" y="102" fill="#064e3b" font-size="14" font-weight="900" text-anchor="middle">apply_leave_request | check_leave_balance | HR RAG</text>
  </g>

  <!-- Sales Agent -->
  <g transform="translate(705, 385)" filter="url(#shadow)">
    <rect width="510" height="135" rx="16" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3.5"/>
    <circle cx="45" cy="38" r="20" fill="#1d4ed8"/>
    <text x="45" y="46" fill="#ffffff" font-size="20" text-anchor="middle">📈</text>
    <text x="75" y="40" fill="#1e3a8a" font-size="20" font-weight="900">Sales Specialist Agent</text>
    <text x="75" y="62" fill="#0f172a" font-size="13" font-weight="700">Revenue Analytics, Orders &amp; Playbooks</text>
    <rect x="20" y="74" width="470" height="45" rx="8" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>
    <text x="235" y="102" fill="#1e40af" font-size="14" font-weight="900" text-anchor="middle">create_sales_order | get_sales_revenue | Sales RAG</text>
  </g>

  <!-- Support Agent -->
  <g transform="translate(1250, 385)" filter="url(#shadow)">
    <rect width="510" height="135" rx="16" fill="#fce7f3" stroke="#be185d" stroke-width="3.5"/>
    <circle cx="45" cy="38" r="20" fill="#be185d"/>
    <text x="45" y="46" fill="#ffffff" font-size="20" text-anchor="middle">🎧</text>
    <text x="75" y="40" fill="#831843" font-size="20" font-weight="900">Support Specialist Agent</text>
    <text x="75" y="62" fill="#0f172a" font-size="13" font-weight="700">Customer Tickets, Troubleshooting &amp; SOPs</text>
    <rect x="20" y="74" width="470" height="45" rx="8" fill="#ffffff" stroke="#db2777" stroke-width="2"/>
    <text x="235" y="102" fill="#9d174d" font-size="14" font-weight="900" text-anchor="middle">create_support_ticket | get_ticket_status | SOP RAG</text>
  </g>

  <!-- Convergence Arrows -->
  <line x1="415" y1="520" x2="800" y2="550" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="960" y1="520" x2="960" y2="550" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrow)"/>
  <line x1="1505" y1="520" x2="1120" y2="550" stroke="#0f172a" stroke-width="3.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- STEP 4: KNOWLEDGE RETRIEVAL & TOOL ENGINE -->
  <!-- ========================================== -->
  <g transform="translate(160, 555)" filter="url(#shadow)">
    <rect width="1600" height="125" rx="16" fill="#fef08a" stroke="#ca8a04" stroke-width="3.5"/>
    <rect x="25" y="20" width="55" height="55" rx="12" fill="#a16207"/>
    <text x="52" y="56" fill="#ffffff" font-size="26" text-anchor="middle">🧠</text>
    <text x="95" y="44" fill="#713f12" font-size="22" font-weight="900">Step 3: Reasoning, Knowledge Retrieval (RAG) &amp; SQL Tools</text>
    <text x="95" y="70" fill="#0f172a" font-size="16" font-weight="700">Groq LLM (Qwen-2.5-32B / Llama-3-70B) combines user query with retrieved knowledge &amp; executes deterministic tools</text>
    
    <!-- 3 Core execution pillars -->
    <g transform="translate(95, 78)">
      <rect width="430" height="36" rx="6" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="215" y="24" fill="#713f12" font-size="13" font-weight="900" text-anchor="middle">🔍 Qdrant Vector DB: FastEmbed 384-dim RAG</text>
    </g>
    <g transform="translate(545, 78)">
      <rect width="450" height="36" rx="6" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="225" y="24" fill="#713f12" font-size="13" font-weight="900" text-anchor="middle">🗄️ PostgreSQL / SQLite: Live SQL Calculations</text>
    </g>
    <g transform="translate(1015, 78)">
      <rect width="490" height="36" rx="6" fill="#ffffff" stroke="#ca8a04" stroke-width="2"/>
      <text x="245" y="24" fill="#713f12" font-size="13" font-weight="900" text-anchor="middle">🛠️ Controlled APIs: Leave, Orders, Tickets, Reports</text>
    </g>
  </g>

  <!-- Arrow down -->
  <line x1="960" y1="680" x2="960" y2="710" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- STEP 5: VALIDATION & HITL SAFETY GATE     -->
  <!-- ========================================== -->
  <g transform="translate(160, 715)" filter="url(#shadow)">
    <rect width="1600" height="155" rx="16" fill="#ffe4e6" stroke="#e11d48" stroke-width="3.5"/>
    <rect x="25" y="20" width="55" height="55" rx="12" fill="#e11d48"/>
    <text x="52" y="56" fill="#ffffff" font-size="26" text-anchor="middle">🛡️</text>
    <text x="95" y="44" fill="#881337" font-size="22" font-weight="900">Step 4: Validation &amp; Human-in-the-Loop (HITL) Safety Gate</text>
    <text x="95" y="70" fill="#0f172a" font-size="16" font-weight="700">Autonomous threshold check prevents unauthorized or high-risk state changes to the enterprise database</text>

    <!-- Branch 1: Auto-Approved -->
    <g transform="translate(95, 82)">
      <rect width="680" height="60" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
      <text x="20" y="26" fill="#064e3b" font-size="16" font-weight="900">✅ Auto-Authorized (Low Risk):</text>
      <text x="20" y="48" fill="#0f172a" font-size="14" font-weight="700">Leave ≤ 3 Days  |  Order ≤ $1,000  →  Committed directly to SQL Database</text>
    </g>

    <!-- Branch 2: HITL Review -->
    <g transform="translate(800, 82)">
      <rect width="705" height="60" rx="10" fill="#ffedd5" stroke="#ea580c" stroke-width="2.5"/>
      <text x="20" y="26" fill="#9a3412" font-size="16" font-weight="900">🛑 Human Review Queue (High Risk):</text>
      <text x="20" y="48" fill="#0f172a" font-size="14" font-weight="700">Leave &gt; 3 Days  |  Order &gt; $1,000  →  Manager Review: [Approve] or [Reject]</text>
    </g>
  </g>

  <!-- Arrow down -->
  <line x1="960" y1="870" x2="960" y2="900" stroke="#0f172a" stroke-width="4.5" marker-end="url(#arrow)"/>

  <!-- ========================================== -->
  <!-- STEP 6: OUTPUT & DELIVERY TIER             -->
  <!-- ========================================== -->
  <g transform="translate(160, 905)" filter="url(#shadow)">
    <rect width="1600" height="110" rx="16" fill="#f0fdf4" stroke="#15803d" stroke-width="3.5"/>
    <rect x="25" y="18" width="55" height="55" rx="12" fill="#15803d"/>
    <text x="52" y="55" fill="#ffffff" font-size="26" text-anchor="middle">⚡</text>
    <text x="95" y="42" fill="#064e3b" font-size="22" font-weight="900">Step 5: Enterprise Output &amp; Multi-Channel Delivery</text>
    <text x="95" y="68" fill="#0f172a" font-size="16" font-weight="700">Grounded response returned to user, transaction forensically audited, and official reports generated</text>
    
    <g transform="translate(95, 75)">
      <text x="0" y="20" fill="#065f46" font-size="14" font-weight="900">• 📝 Tamper-Evident Audit Ledger (audit_logs table)</text>
      <text x="460" y="20" fill="#065f46" font-size="14" font-weight="900">• 📑 Automated PDF &amp; Excel Reports (ReportLab)</text>
      <text x="950" y="20" fill="#065f46" font-size="14" font-weight="900">• ⚡ Live WebSocket Streaming (/ws/chat) to React UI</text>
    </g>
  </g>

</svg>'''
    return svg

def main():
    svg_data = build_simple_methodology()
    
    # Save SVG
    svg_path = r'C:\Users\HP\Downloads\frontend\proposed_methodology_simple.svg'
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print('Wrote simple methodology SVG:', svg_path)

    # HTML wrapper for Chrome rendering
    html_path = r'C:\Users\HP\Downloads\frontend\backend\reports\simple_methodology_render.html'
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
    out_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_simple.png'
    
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
        print(f'Rendered Simple Methodology PNG! Size: {os.path.getsize(out_png):,} bytes')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\backend\reports\proposed_methodology_simple.png')
        shutil.copy(out_png, r'C:\Users\HP\Downloads\frontend\frontend\public\proposed_methodology_simple.png')
        shutil.copy(out_png, r'C:\Users\HP\.gemini\antigravity\brain\101d6728-81d2-4307-bd44-5a99d3d170a0\proposed_methodology_simple.png')

if __name__ == '__main__':
    main()
