import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Bar, Doughnut } from 'react-chartjs-2';
import {
  GitBranch,
  BarChart3,
  Database,
  ShieldCheck,
  Bot,
  FileSearch,
  CheckCircle2,
  ArrowRight,
  UserCheck,
} from 'lucide-react';
import { useTheme } from '../../context/ThemeContext';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

const PORTAL_CONFIG = {
  sales: {
    accent: '#10b981',
    accentBg: 'rgba(16, 185, 129, 0.14)',
    accentBorder: 'rgba(16, 185, 129, 0.35)',
    flowTitle: 'Sales Agent Execution Pipeline',
    flowBadge: 'ReAct + RAG + HITL',
    chartTitle: 'Recent Revenue & Deal Flow',
    chartBadge: 'Live Order Telemetry',
    actor: 'Sales Director',
    agent: 'Sales Copilot',
    dbSource: 'PostgreSQL Orders',
    ragSource: 'Sales Playbook (Qdrant)',
    gate: 'HITL Deal Review',
    output: 'Revenue & Reports',
  },
  hr: {
    accent: '#a855f7',
    accentBg: 'rgba(168, 85, 247, 0.14)',
    accentBorder: 'rgba(168, 85, 247, 0.35)',
    flowTitle: 'HR Sentinel Workflow Diagram',
    flowBadge: 'Policy RAG + Leave DB',
    chartTitle: 'Workforce & Leave Distribution',
    chartBadge: 'Live HR Metrics',
    actor: 'HR Manager',
    agent: 'HR Sentinel',
    dbSource: 'Employees & Leaves DB',
    ragSource: 'HR Policy (Qdrant)',
    gate: 'Leave Approval Queue',
    output: 'Compliance & PDF',
  },
  support: {
    accent: '#0ea5e9',
    accentBg: 'rgba(14, 165, 233, 0.14)',
    accentBorder: 'rgba(14, 165, 233, 0.35)',
    flowTitle: 'Helpdesk Triage Architecture',
    flowBadge: 'SLA Triage + SOP RAG',
    chartTitle: 'Ticket Triage & SLA Breakdown',
    chartBadge: 'Live Queue Metrics',
    actor: 'Support Lead',
    agent: 'Support Agent',
    dbSource: 'Support Tickets DB',
    ragSource: 'Support SOP (Qdrant)',
    gate: 'Tier 2/3 Escalation',
    output: 'SLA Resolution',
  },
  admin: {
    accent: '#ef4444',
    accentBg: 'rgba(239, 68, 68, 0.14)',
    accentBorder: 'rgba(239, 68, 68, 0.35)',
    flowTitle: 'LangGraph Supervisor & RBAC Flow',
    flowBadge: 'Zero-Trust Routing',
    chartTitle: 'Department Coordination Load',
    chartBadge: 'Active Channels',
    actor: 'System Admin',
    agent: 'LangGraph Supervisor',
    dbSource: 'Audit & RBAC DB',
    ragSource: 'All Knowledge Stores',
    gate: 'Global HITL Queue',
    output: 'Governance & Logs',
  },
  overview: {
    accent: '#6366f1',
    accentBg: 'rgba(99, 102, 241, 0.14)',
    accentBorder: 'rgba(99, 102, 241, 0.35)',
    flowTitle: 'Multi-Agent Enterprise Architecture',
    flowBadge: 'LangGraph Orchestrator',
    chartTitle: 'Autonomous Agent Coverage',
    chartBadge: 'Platform Topology',
    actor: 'Authenticated User',
    agent: 'Supervisor Router',
    dbSource: 'Relational DB',
    ragSource: 'Qdrant Vector RAG',
    gate: 'HITL Approval Gate',
    output: 'Audited Response',
  },
};

function buildChartConfig(portal, stats, isLight) {
  const textColor = isLight ? '#334155' : '#94a3b8';
  const gridColor = isLight ? 'rgba(15, 23, 42, 0.06)' : 'rgba(255, 255, 255, 0.06)';

  const baseTooltip = {
    backgroundColor: isLight ? 'rgba(255, 255, 255, 0.98)' : 'rgba(15, 23, 42, 0.94)',
    titleColor: isLight ? '#0f172a' : '#f8fafc',
    bodyColor: isLight ? '#475569' : '#cbd5e1',
    borderColor: isLight ? 'rgba(203, 213, 225, 0.9)' : 'rgba(148, 163, 184, 0.25)',
    borderWidth: 1,
    padding: 10,
  };

  if (portal === 'sales') {
    const orders = stats?.recent_orders || [];
    const hasOrders = orders.length > 0;
    const labels = hasOrders
      ? orders.map((o) => `Order #${o.id}`)
      : ['Prospecting', 'Qualified', 'Proposal', 'Closed Won'];
    const values = hasOrders
      ? orders.map((o) => Number(o.amount || 0))
      : [4200, 6800, 8950, Number(stats?.quarterly_revenue || 10500)];

    return {
      type: 'bar',
      data: {
        labels,
        datasets: [
          {
            label: hasOrders ? 'Order Amount ($)' : 'Pipeline Value ($)',
            data: values,
            backgroundColor: isLight ? 'rgba(16, 185, 129, 0.78)' : 'rgba(52, 211, 153, 0.72)',
            borderColor: '#10b981',
            borderWidth: 1.5,
            borderRadius: 8,
            maxBarThickness: 44,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            ...baseTooltip,
            callbacks: {
              label: (ctx) => ` $${Number(ctx.parsed.y || 0).toLocaleString('en-US', { minimumFractionDigits: 2 })}`,
            },
          },
        },
        scales: {
          y: {
            beginAtZero: true,
            grid: { color: gridColor },
            ticks: {
              color: textColor,
              callback: (v) => `$${Number(v).toLocaleString()}`,
            },
          },
          x: {
            grid: { display: false },
            ticks: { color: textColor },
          },
        },
      },
    };
  }

  if (portal === 'hr') {
    const active = Math.max(Number(stats?.active_employees || 0), 1);
    const pending = Number(stats?.pending_leaves || 0);
    const issues = Number(stats?.compliance_issues || 0);
    const compliant = Math.max(active - issues, 0);

    return {
      type: 'doughnut',
      data: {
        labels: ['Compliant Staff', 'Pending Leaves', 'Compliance Alerts'],
        datasets: [
          {
            data: [compliant, pending, issues],
            backgroundColor: [
              'rgba(168, 85, 247, 0.85)',
              'rgba(16, 185, 129, 0.85)',
              'rgba(239, 68, 68, 0.85)',
            ],
            borderColor: isLight ? '#ffffff' : '#0f172a',
            borderWidth: 2,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '62%',
        plugins: {
          legend: {
            position: 'right',
            labels: { color: textColor, boxWidth: 12, padding: 14, font: { size: 12, weight: 600 } },
          },
          tooltip: baseTooltip,
        },
      },
    };
  }

  if (portal === 'support') {
    return {
      type: 'bar',
      data: {
        labels: ['Unresolved', 'High Priority', 'SLA Escalations', 'Resolved'],
        datasets: [
          {
            label: 'Tickets',
            data: [
              Number(stats?.unresolved || 0),
              Number(stats?.high_priority || 0),
              Number(stats?.sla_risk || 0),
              Number(stats?.resolved || 0),
            ],
            backgroundColor: [
              'rgba(99, 102, 241, 0.82)',
              'rgba(239, 68, 68, 0.82)',
              'rgba(245, 158, 11, 0.82)',
              'rgba(16, 185, 129, 0.82)',
            ],
            borderRadius: 8,
            maxBarThickness: 42,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: baseTooltip,
        },
        scales: {
          y: {
            beginAtZero: true,
            grid: { color: gridColor },
            ticks: { color: textColor, stepSize: 1 },
          },
          x: {
            grid: { display: false },
            ticks: { color: textColor },
          },
        },
      },
    };
  }

  if (portal === 'admin') {
    const threads = stats?.threads || [];
    const counts = { hr: 0, sales: 0, support: 0, admin: 0 };
    threads.forEach((t) => {
      const d = (t.dept || 'admin').toLowerCase();
      if (counts[d] !== undefined) counts[d] += 1;
      else counts.admin += 1;
    });

    return {
      type: 'doughnut',
      data: {
        labels: ['HR Channels', 'Sales Channels', 'Support Channels', 'Admin / Core'],
        datasets: [
          {
            data: [
              counts.hr || 1,
              counts.sales || 1,
              counts.support || 1,
              counts.admin || 1,
            ],
            backgroundColor: [
              'rgba(168, 85, 247, 0.85)',
              'rgba(16, 185, 129, 0.85)',
              'rgba(14, 165, 233, 0.85)',
              'rgba(239, 68, 68, 0.85)',
            ],
            borderColor: isLight ? '#ffffff' : '#0f172a',
            borderWidth: 2,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '62%',
        plugins: {
          legend: {
            position: 'right',
            labels: { color: textColor, boxWidth: 12, padding: 14, font: { size: 12, weight: 600 } },
          },
          tooltip: baseTooltip,
        },
      },
    };
  }

  return {
    type: 'bar',
    data: {
      labels: ['HR Sentinel', 'Sales Copilot', 'Support Triage', 'RBAC Guard'],
      datasets: [
        {
          label: 'Capabilities & Endpoints',
          data: [8, 7, 6, 9],
          backgroundColor: [
            'rgba(168, 85, 247, 0.8)',
            'rgba(16, 185, 129, 0.8)',
            'rgba(14, 165, 233, 0.8)',
            'rgba(99, 102, 241, 0.8)',
          ],
          borderRadius: 8,
          maxBarThickness: 42,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false }, tooltip: baseTooltip },
      scales: {
        y: { beginAtZero: true, grid: { color: gridColor }, ticks: { color: textColor } },
        x: { grid: { display: false }, ticks: { color: textColor } },
      },
    },
  };
}

function FlowNode({ icon: Icon, title, subtitle, color, isLight }) {
  return (
    <div
      style={{
        background: isLight ? '#ffffff' : 'rgba(15, 23, 42, 0.7)',
        border: `1px solid ${color}45`,
        borderRadius: '10px',
        padding: '0.65rem 0.75rem',
        display: 'flex',
        alignItems: 'center',
        gap: '0.55rem',
        minWidth: 0,
        boxShadow: isLight ? '0 2px 8px rgba(15, 23, 42, 0.04)' : 'none',
      }}
    >
      <div
        style={{
          width: '30px',
          height: '30px',
          borderRadius: '8px',
          background: `${color}1f`,
          color,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          flexShrink: 0,
        }}
      >
        <Icon size={16} />
      </div>
      <div style={{ minWidth: 0 }}>
        <div
          style={{
            fontSize: '0.78rem',
            fontWeight: 700,
            color: isLight ? '#0f172a' : '#f8fafc',
            whiteSpace: 'nowrap',
            overflow: 'hidden',
            textOverflow: 'ellipsis',
          }}
        >
          {title}
        </div>
        <div
          style={{
            fontSize: '0.68rem',
            color: isLight ? '#64748b' : '#94a3b8',
            whiteSpace: 'nowrap',
            overflow: 'hidden',
            textOverflow: 'ellipsis',
          }}
        >
          {subtitle}
        </div>
      </div>
    </div>
  );
}

export default function PortalTopDiagrams({ portal = 'sales', stats = {} }) {
  const { isLight } = useTheme();
  const cfg = PORTAL_CONFIG[portal] || PORTAL_CONFIG.sales;
  const chart = buildChartConfig(portal, stats, isLight);

  return (
    <div
      style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(340px, 1fr))',
        gap: '1.5rem',
      }}
    >
      {/* Left: Domain Architecture / Workflow Diagram */}
      <div
        style={{
          background: 'var(--bg-dark)',
          border: '1px solid var(--border-color)',
          borderRadius: 'var(--radius-lg)',
          padding: '1.35rem 1.5rem',
          display: 'flex',
          flexDirection: 'column',
          gap: '1rem',
          boxShadow: isLight ? '0 6px 20px rgba(15, 23, 42, 0.04)' : 'var(--panel-shadow)',
        }}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem' }}>
            <GitBranch size={18} color={cfg.accent} />
            <h2 style={{ fontSize: '1.05rem', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>
              {cfg.flowTitle}
            </h2>
          </div>
          <span
            style={{
              fontSize: '0.72rem',
              fontWeight: 700,
              padding: '0.2rem 0.6rem',
              borderRadius: '999px',
              background: cfg.accentBg,
              border: `1px solid ${cfg.accentBorder}`,
              color: cfg.accent,
            }}
          >
            {cfg.flowBadge}
          </span>
        </div>

        {/* Visual Pipeline Diagram */}
        <div
          style={{
            background: isLight ? 'rgba(248, 250, 252, 0.9)' : 'rgba(2, 6, 23, 0.45)',
            border: '1px dashed var(--border-color)',
            borderRadius: 'var(--radius-md)',
            padding: '1rem',
            display: 'flex',
            flexDirection: 'column',
            gap: '0.75rem',
            flex: 1,
            justifyContent: 'center',
          }}
        >
          {/* Row 1: User -> RBAC -> Agent */}
          <div style={{ display: 'grid', gridTemplateColumns: '1fr auto 1fr auto 1fr', alignItems: 'center', gap: '0.4rem' }}>
            <FlowNode icon={UserCheck} title={cfg.actor} subtitle="JWT Auth" color="#6366f1" isLight={isLight} />
            <ArrowRight size={15} color={cfg.accent} />
            <FlowNode icon={ShieldCheck} title="RBAC Guard" subtitle="LangGraph Route" color="#f59e0b" isLight={isLight} />
            <ArrowRight size={15} color={cfg.accent} />
            <FlowNode icon={Bot} title={cfg.agent} subtitle="Groq LLM ReAct" color={cfg.accent} isLight={isLight} />
          </div>

          {/* Connector hint */}
          <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '0.5rem', fontSize: '0.7rem', color: 'var(--text-muted)', fontWeight: 600 }}>
            <span>↓ Tool Calls & Semantic Retrieval ↓</span>
          </div>

          {/* Row 2: Grounding + HITL + Output */}
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, minmax(0, 1fr))', gap: '0.6rem' }}>
            <FlowNode icon={Database} title={cfg.dbSource} subtitle="Live SQL Queries" color="#3b82f6" isLight={isLight} />
            <FlowNode icon={FileSearch} title={cfg.ragSource} subtitle="FastEmbed Vectors" color="#14b8a6" isLight={isLight} />
            <FlowNode icon={ShieldCheck} title={cfg.gate} subtitle="Human-in-the-Loop" color="#ec4899" isLight={isLight} />
            <FlowNode icon={CheckCircle2} title={cfg.output} subtitle="Audited Result" color={cfg.accent} isLight={isLight} />
          </div>
        </div>
      </div>

      {/* Right: Live Portal Analytics Chart */}
      <div
        style={{
          background: 'var(--bg-dark)',
          border: '1px solid var(--border-color)',
          borderRadius: 'var(--radius-lg)',
          padding: '1.35rem 1.5rem',
          display: 'flex',
          flexDirection: 'column',
          gap: '1rem',
          boxShadow: isLight ? '0 6px 20px rgba(15, 23, 42, 0.04)' : 'var(--panel-shadow)',
        }}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem' }}>
            <BarChart3 size={18} color={cfg.accent} />
            <h2 style={{ fontSize: '1.05rem', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>
              {cfg.chartTitle}
            </h2>
          </div>
          <span
            style={{
              fontSize: '0.72rem',
              fontWeight: 700,
              padding: '0.2rem 0.6rem',
              borderRadius: '999px',
              background: cfg.accentBg,
              border: `1px solid ${cfg.accentBorder}`,
              color: cfg.accent,
            }}
          >
            {cfg.chartBadge}
          </span>
        </div>

        <div style={{ position: 'relative', height: '215px', width: '100%' }}>
          {chart.type === 'doughnut' ? (
            <Doughnut data={chart.data} options={chart.options} />
          ) : (
            <Bar data={chart.data} options={chart.options} />
          )}
        </div>
      </div>
    </div>
  );
}
