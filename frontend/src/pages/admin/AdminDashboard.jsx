import { 
  Shield, Settings, Server, Users, ShieldAlert, KeyRound, 
  ShieldCheck, ArrowRight, Sparkles, Inbox, MessageSquare, 
  Bot, Clock, Activity, CheckCircle, ExternalLink 
} from 'lucide-react';
import { Link } from 'react-router-dom';
import { useTheme } from '../../context/ThemeContext';
import { useCoordination } from '../../context/CoordinationContext';
import PortalTopDiagrams from '../../components/dashboard/PortalTopDiagrams';

export default function AdminDashboard() {
  const { isLight } = useTheme();
  const { threads } = useCoordination();

  const adminModules = [
    {
      title: 'Active Coordination Hub',
      desc: 'Supervise live multi-agent communication, cross-department requests, and task routing',
      icon: Inbox,
      link: '/coordination',
      color: '#8b5cf6'
    },
    {
      title: 'Audit Trail & Logs',
      desc: 'Inspect tamper-evident records of agent actions, tool calls, and user queries',
      icon: ShieldAlert,
      link: '/admin/audit-logs',
      color: '#ef4444'
    },
    {
      title: 'Enterprise Users',
      desc: 'Manage active user credentials, assigned departments, and roles',
      icon: Users,
      link: '/admin/users',
      color: '#3b82f6'
    },
    {
      title: 'Role-Based Access (RBAC)',
      desc: 'Define security scope for Executive, HR, Sales, Support, and Employees',
      icon: ShieldCheck,
      link: '/admin/roles',
      color: '#10b981'
    },
    {
      title: 'Permission Matrix',
      desc: 'Configure tool-level and endpoint authorization controls across roles',
      icon: KeyRound,
      link: '/admin/permissions',
      color: '#f59e0b'
    }
  ];

  const getDeptColor = (dept) => {
    switch (dept?.toLowerCase()) {
      case 'hr': return '#a855f7';
      case 'sales': return '#10b981';
      case 'support': return '#0ea5e9';
      case 'admin': return '#ef4444';
      default: return '#6366f1';
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
      {/* Visual Header Banner */}
      <div style={{
        background: isLight 
          ? 'linear-gradient(135deg, rgba(254, 242, 242, 0.96) 0%, rgba(238, 242, 255, 0.94) 50%, rgba(240, 253, 250, 0.96) 100%), url("https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1200&q=80") center/cover no-repeat'
          : 'linear-gradient(135deg, rgba(239, 68, 68, 0.25) 0%, rgba(99, 102, 241, 0.22) 50%, rgba(13, 148, 136, 0.18) 100%), url("https://images.unsplash.com/photo-1558494949-ef010cbdcc31?auto=format&fit=crop&w=1200&q=80") center/cover no-repeat',
        borderRadius: 'var(--radius-lg)',
        border: '1px solid rgba(239, 68, 68, 0.35)',
        padding: '2.2rem 2.5rem',
        position: 'relative',
        overflow: 'hidden',
        boxShadow: isLight ? '0 16px 40px -10px rgba(15, 23, 42, 0.08)' : 'var(--panel-shadow)',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        flexWrap: 'wrap',
        gap: '1.5rem',
        transition: 'all 0.3s ease'
      }}>
        <div style={{ 
          position: 'absolute', 
          inset: 0, 
          background: isLight 
            ? 'linear-gradient(90deg, rgba(255, 255, 255, 0.95) 0%, rgba(255, 255, 255, 0.82) 60%, rgba(255, 255, 255, 0.45) 100%)' 
            : 'linear-gradient(90deg, rgba(2, 6, 23, 0.94) 0%, rgba(2, 6, 23, 0.82) 60%, rgba(2, 6, 23, 0.5) 100%)', 
          pointerEvents: 'none' 
        }} />

        <div style={{ position: 'relative', zIndex: 1, maxWidth: '680px' }}>
          <div style={{ 
            display: 'inline-flex', 
            alignItems: 'center', 
            gap: '0.45rem', 
            padding: '0.35rem 0.85rem', 
            borderRadius: 'var(--radius-full)', 
            background: isLight ? 'rgba(239, 68, 68, 0.12)' : 'rgba(239, 68, 68, 0.2)', 
            border: isLight ? '1px solid rgba(239, 68, 68, 0.35)' : '1px solid rgba(239, 68, 68, 0.4)', 
            color: isLight ? '#dc2626' : '#f87171', 
            fontSize: '0.8rem', 
            fontWeight: 700, 
            marginBottom: '0.75rem' 
          }}>
            <Sparkles size={14} color={isLight ? '#dc2626' : '#f87171'} /> Platform Governance & Zero Trust Security
          </div>
          <h1 style={{ fontSize: '2.2rem', fontWeight: '800', marginBottom: '0.5rem', color: isLight ? '#0f172a' : '#fff', letterSpacing: '-0.5px' }}>
            System Administration
          </h1>
          <p style={{ color: isLight ? '#475569' : 'var(--text-sub)', fontSize: '0.96rem', lineHeight: 1.6, margin: 0 }}>
            Global platform governance, multi-agent coordination, tamper-evident audit trails, and role-based access control (RBAC).
          </p>
        </div>

        <div style={{ position: 'relative', zIndex: 1, display: 'flex', gap: '0.75rem', alignItems: 'center' }}>
          <div style={{ 
            background: isLight ? '#ffffff' : 'rgba(2, 6, 23, 0.85)', 
            border: '1px solid rgba(16, 185, 129, 0.4)', 
            padding: '0.6rem 1.1rem', 
            borderRadius: 'var(--radius-md)', 
            display: 'flex', 
            alignItems: 'center', 
            gap: '0.5rem', 
            color: isLight ? '#047857' : '#34d399', 
            fontSize: '0.85rem', 
            fontWeight: 700,
            boxShadow: isLight ? '0 4px 15px rgba(16, 185, 129, 0.12)' : 'none'
          }}>
            <span style={{ width: '8px', height: '8px', borderRadius: '50%', background: '#10b981', boxShadow: '0 0 8px #10b981' }}></span>
            Cluster: 4 Agents Healthy & Coordinated
          </div>
        </div>
      </div>

      {/* Top Portal Diagrams */}
      <PortalTopDiagrams portal="admin" stats={{ threads }} />

      {/* Admin Modules Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '1.25rem' }}>
        {adminModules.map((mod, i) => (
          <Link
            key={i}
            to={mod.link}
            style={{
              textDecoration: 'none',
              background: 'var(--bg-dark)',
              border: '1px solid var(--border-color)',
              borderRadius: 'var(--radius-lg)',
              padding: '1.5rem',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              gap: '1rem',
              color: 'var(--text-main)',
              transition: 'all 0.2s',
              boxShadow: 'var(--panel-shadow)'
            }}
            className="hover-lift"
          >
            <div>
              <div style={{ width: 44, height: 44, borderRadius: '12px', background: `${mod.color}20`, border: `1px solid ${mod.color}40`, display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '0.85rem' }}>
                <mod.icon size={22} color={mod.color} />
              </div>
              <h3 style={{ margin: '0 0 0.35rem 0', fontSize: '1.1rem', fontWeight: 700 }}>{mod.title}</h3>
              <p style={{ margin: 0, fontSize: '0.84rem', color: 'var(--text-muted)', lineHeight: 1.45 }}>{mod.desc}</p>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem', color: mod.color, fontSize: '0.84rem', fontWeight: 700 }}>
              Access Module <ArrowRight size={15} />
            </div>
          </Link>
        ))}
      </div>

      {/* ACTIVE MULTI-AGENT COORDINATION HUB (Prominent Administrator View) */}
      <div style={{ 
        background: 'var(--bg-dark)', 
        border: '1px solid var(--border-color)', 
        borderRadius: 'var(--radius-lg)', 
        padding: '1.75rem', 
        boxShadow: 'var(--panel-shadow)',
        display: 'flex',
        flexDirection: 'column',
        gap: '1.25rem'
      }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem' }}>
          <div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.2rem' }}>
              <Inbox size={20} color="var(--primary-color)" />
              <h2 style={{ fontSize: '1.25rem', fontWeight: 800, margin: 0, color: isLight ? '#0f172a' : '#fff' }}>
                Active Multi-Agent Coordination Hub
              </h2>
              <span style={{ 
                background: 'rgba(99, 102, 241, 0.15)', 
                color: 'var(--primary-color)', 
                border: '1px solid rgba(99, 102, 241, 0.35)', 
                padding: '0.15rem 0.6rem', 
                borderRadius: 'var(--radius-full)', 
                fontSize: '0.72rem', 
                fontWeight: 700 
              }}>
                {threads.length} Channels Overseen
              </span>
            </div>
            <p style={{ color: 'var(--text-muted)', fontSize: '0.88rem', margin: 0 }}>
              Live cross-departmental agent routing, task handovers, and managerial approvals monitored by LangGraph Supervisor.
            </p>
          </div>

          <Link 
            to="/coordination"
            style={{
              textDecoration: 'none',
              background: 'var(--primary-color)',
              color: '#fff',
              padding: '0.6rem 1.15rem',
              borderRadius: 'var(--radius-md)',
              fontSize: '0.84rem',
              fontWeight: 700,
              display: 'flex',
              alignItems: 'center',
              gap: '0.45rem',
              boxShadow: 'var(--accent-glow)'
            }}
            className="hover-lift"
          >
            Open Full Coordination Hub <ExternalLink size={14} />
          </Link>
        </div>

        {/* Live Channel Cards Grid */}
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '1rem' }}>
          {threads.slice(0, 4).map((t) => {
            const deptColor = getDeptColor(t.dept);
            return (
              <div 
                key={t.id}
                style={{
                  background: isLight ? '#ffffff' : 'var(--bg-card)',
                  border: isLight ? '1px solid rgba(226, 232, 240, 0.95)' : '1px solid var(--border-color)',
                  borderRadius: 'var(--radius-md)',
                  padding: '1.2rem',
                  display: 'flex',
                  flexDirection: 'column',
                  justifyContent: 'space-between',
                  gap: '0.85rem',
                  boxShadow: isLight ? '0 4px 15px rgba(15, 23, 42, 0.04)' : 'none',
                  transition: 'all 0.2s ease'
                }}
                className="hover-lift"
              >
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.45rem' }}>
                    <span style={{ 
                      background: `${deptColor}18`, 
                      color: deptColor, 
                      border: `1px solid ${deptColor}40`, 
                      padding: '0.15rem 0.55rem', 
                      borderRadius: '4px', 
                      fontSize: '0.7rem', 
                      fontWeight: 800,
                      textTransform: 'uppercase'
                    }}>
                      {t.dept} Department
                    </span>
                    <span style={{ 
                      fontSize: '0.72rem', 
                      fontWeight: 700,
                      color: t.status === 'Active' ? '#10b981' : (t.status === 'Under Review' ? '#f59e0b' : '#3b82f6'),
                      display: 'flex',
                      alignItems: 'center',
                      gap: '0.35rem'
                    }}>
                      <span style={{ width: '6px', height: '6px', borderRadius: '50%', background: t.status === 'Active' ? '#10b981' : (t.status === 'Under Review' ? '#f59e0b' : '#3b82f6') }}></span>
                      {t.status}
                    </span>
                  </div>

                  <h4 style={{ fontSize: '0.98rem', fontWeight: 700, margin: '0 0 0.35rem 0', color: isLight ? '#0f172a' : '#fff' }}>
                    {t.title}
                  </h4>
                  <p style={{ fontSize: '0.82rem', color: 'var(--text-muted)', lineHeight: 1.45, margin: 0, overflow: 'hidden', textOverflow: 'ellipsis', display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical' }}>
                    {t.preview}
                  </p>
                </div>

                <div style={{ 
                  display: 'flex', 
                  justifyContent: 'space-between', 
                  alignItems: 'center', 
                  paddingTop: '0.65rem', 
                  borderTop: isLight ? '1px solid rgba(241, 245, 249, 1)' : '1px solid rgba(255,255,255,0.06)',
                  fontSize: '0.76rem',
                  color: 'var(--text-muted)'
                }}>
                  <span style={{ display: 'flex', alignItems: 'center', gap: '0.3rem' }}>
                    <Bot size={13} color="var(--primary-color)" />
                    {t.agent || 'Worker Agent'}
                  </span>
                  <Link 
                    to="/coordination" 
                    style={{ textDecoration: 'none', color: 'var(--primary-color)', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '0.25rem' }}
                  >
                    View Thread <ArrowRight size={13} />
                  </Link>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Active Agent Microservices List */}
      <div style={{ background: 'var(--bg-dark)', border: '1px solid var(--border-color)', borderRadius: 'var(--radius-lg)', padding: '2rem', boxShadow: 'var(--panel-shadow)' }}>
        <h2 style={{ fontSize: '1.25rem', marginBottom: '1.5rem', fontWeight: 700 }}>Active Agent Microservices</h2>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
          {[
            { name: 'Coordinator Agent (Supervisor)', role: 'Intent Parsing & Dynamic Routing', framework: 'LangGraph' },
            { name: 'HR Agent Worker', role: 'Leave Management & Policy Ingestion', framework: 'LangChain ReAct' },
            { name: 'Sales Agent Worker', role: 'Revenue Queries & Transaction Execution', framework: 'LangChain ReAct' },
            { name: 'Customer Support Agent', role: 'Ticket Triage & Human Escalations', framework: 'LangChain ReAct' },
            { name: 'Qdrant Vector Engine', role: 'BGE Semantic Embeddings (Cosine 384-d)', framework: 'FastEmbed / Qdrant' },
          ].map((agent, i) => (
            <div key={i} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', paddingBottom: '1rem', borderBottom: '1px solid var(--border-color)' }}>
              <div>
                <span style={{ fontWeight: 700, display: 'block', fontSize: '1rem', color: isLight ? '#0f172a' : '#fff' }}>{agent.name}</span>
                <span style={{ color: 'var(--text-muted)', fontSize: '0.85rem' }}>{agent.role}</span>
              </div>
              <span style={{ background: 'rgba(16, 185, 129, 0.12)', color: '#10b981', border: '1px solid rgba(16, 185, 129, 0.3)', padding: '0.25rem 0.85rem', borderRadius: 'var(--radius-full)', fontSize: '0.8rem', fontWeight: 700 }}>
                {agent.framework}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
