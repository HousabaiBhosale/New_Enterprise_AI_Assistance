import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import {
  Calendar, Clock, CheckCircle2, XCircle, Lock, RefreshCw,
  MessageSquare, ShieldCheck, AlertCircle, PlusCircle
} from 'lucide-react';
import { hrService } from '../services/hrService';
import { useTheme } from '../context/ThemeContext';
import LeaveReasonCharts, { groupLeavesByReason } from '../components/dashboard/LeaveReasonCharts';

export default function MyLeaves() {
  const { isLight } = useTheme();
  const [employee, setEmployee] = useState(null);
  const [leaves, setLeaves] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [statusFilter, setStatusFilter] = useState('All');
  const [daysInput, setDaysInput] = useState('2');
  const [reasonInput, setReasonInput] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [submitNotice, setSubmitNotice] = useState(null);

  const fetchLeaves = async (silent = false) => {
    if (!silent) {
      setLoading(true);
      setError(null);
    }
    try {
      const data = await hrService.getMyLeaves();
      setEmployee(data.employee || null);
      setLeaves(data.leave_requests || []);
    } catch (err) {
      console.error('Failed to load employee leaves', err);
      if (!silent) {
        setError(err.message || 'Unable to load applied leaves.');
      }
    } finally {
      if (!silent) {
        setLoading(false);
      }
    }
  };

  useEffect(() => {
    fetchLeaves(false);

    const handleRefresh = () => fetchLeaves(true);
    window.addEventListener('focus', handleRefresh);
    window.addEventListener('enterprise-leave-updated', handleRefresh);
    const pollId = setInterval(() => fetchLeaves(true), 4000);

    return () => {
      window.removeEventListener('focus', handleRefresh);
      window.removeEventListener('enterprise-leave-updated', handleRefresh);
      clearInterval(pollId);
    };
  }, []);

  const handleDirectApply = async (e) => {
    e.preventDefault();
    const numDays = parseInt(daysInput, 10);
    if (!numDays || numDays <= 0 || !reasonInput.trim()) return;
    setSubmitting(true);
    setSubmitNotice(null);
    try {
      const res = await hrService.applyLeave(numDays, reasonInput.trim());
      setSubmitNotice({
        type: res.auto_approved ? 'approved' : 'pending',
        message: res.message
      });
      setReasonInput('');
      await fetchLeaves(false);
    } catch (err) {
      setSubmitNotice({
        type: 'error',
        message: err.message || 'Unable to submit leave request.'
      });
    } finally {
      setSubmitting(false);
    }
  };

  const isPendingStatus = (status) => {
    const s = (status || '').toLowerCase();
    return s === 'pending' || s === 'pending approval';
  };

  const pendingCount = leaves.filter((l) => isPendingStatus(l.status)).length;
  const approvedCount = leaves.filter((l) => (l.status || '').toLowerCase() === 'approved').length;
  const rejectedCount = leaves.filter((l) => (l.status || '').toLowerCase() === 'rejected').length;

  const filteredLeaves = leaves.filter((item) => {
    if (statusFilter === 'All') return true;
    if (statusFilter === 'Pending') return isPendingStatus(item.status);
    return (item.status || '').toLowerCase() === statusFilter.toLowerCase();
  });

  const getStatusBadge = (status) => {
    const s = (status || '').toLowerCase();
    if (s === 'approved') {
      return {
        bg: isLight ? 'rgba(16, 185, 129, 0.12)' : 'rgba(16, 185, 129, 0.16)',
        border: 'rgba(16, 185, 129, 0.35)',
        color: isLight ? '#047857' : '#34d399',
        icon: CheckCircle2
      };
    }
    if (s === 'rejected') {
      return {
        bg: isLight ? 'rgba(239, 68, 68, 0.12)' : 'rgba(239, 68, 68, 0.16)',
        border: 'rgba(239, 68, 68, 0.35)',
        color: isLight ? '#b91c1c' : '#f87171',
        icon: XCircle
      };
    }
    return {
      bg: isLight ? 'rgba(245, 158, 11, 0.12)' : 'rgba(245, 158, 11, 0.16)',
      border: 'rgba(245, 158, 11, 0.35)',
      color: isLight ? '#b45309' : '#fbbf24',
      icon: Clock
    };
  };

  const cardSurface = isLight ? '#ffffff' : 'var(--bg-dark)';
  const cardBorder = isLight ? '1px solid rgba(226, 232, 240, 0.95)' : '1px solid var(--border-color)';

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.75rem' }}>
      {/* Header Banner */}
      <div style={{
        background: isLight
          ? 'linear-gradient(135deg, rgba(239, 246, 255, 0.98) 0%, rgba(238, 242, 255, 0.95) 55%, rgba(240, 253, 250, 0.98) 100%)'
          : 'linear-gradient(135deg, rgba(59, 130, 246, 0.22) 0%, rgba(99, 102, 241, 0.18) 55%, rgba(20, 184, 166, 0.14) 100%)',
        borderRadius: 'var(--radius-lg)',
        border: isLight ? '1px solid rgba(59, 130, 246, 0.28)' : '1px solid rgba(59, 130, 246, 0.35)',
        padding: '2rem 2.25rem',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        flexWrap: 'wrap',
        gap: '1.5rem',
        boxShadow: isLight ? '0 14px 34px -10px rgba(15, 23, 42, 0.08)' : 'var(--panel-shadow)'
      }}>
        <div style={{ maxWidth: '640px' }}>
          <div style={{
            display: 'inline-flex',
            alignItems: 'center',
            gap: '0.45rem',
            padding: '0.3rem 0.8rem',
            borderRadius: 'var(--radius-full)',
            background: isLight ? 'rgba(37, 99, 235, 0.1)' : 'rgba(59, 130, 246, 0.2)',
            border: '1px solid rgba(59, 130, 246, 0.35)',
            color: isLight ? '#1d4ed8' : '#60a5fa',
            fontSize: '0.78rem',
            fontWeight: 700,
            marginBottom: '0.7rem'
          }}>
            <Lock size={13} /> Employee Leave Tracker (Read-Only)
          </div>
          <h1 style={{ fontSize: '2rem', fontWeight: 800, margin: '0 0 0.45rem 0', color: isLight ? '#0f172a' : '#fff' }}>
            My Applied Leaves
          </h1>
          <p style={{ margin: 0, color: isLight ? '#475569' : 'var(--text-sub)', fontSize: '0.95rem', lineHeight: 1.55 }}>
            Track every leave application you submitted, along with its live HR Manager decision status.
            {employee ? ` Linked profile: ${employee.name} (Employee #${employee.id}, ${employee.department}).` : ''}
          </p>
        </div>

        <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'center', flexWrap: 'wrap' }}>
          <button
            onClick={() => fetchLeaves(false)}
            disabled={loading}
            style={{
              background: isLight ? '#ffffff' : 'rgba(15, 23, 42, 0.7)',
              border: isLight ? '1px solid rgba(203, 213, 225, 0.95)' : '1px solid var(--border-color)',
              color: isLight ? '#0f172a' : 'var(--text-main)',
              padding: '0.68rem 1.1rem',
              borderRadius: 'var(--radius-md)',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
              cursor: 'pointer',
              fontWeight: 600
            }}
            className="hover-lift"
          >
            <RefreshCw size={15} className={loading ? 'animate-spin' : ''} /> Refresh
          </button>
          <Link
            to="/chat"
            style={{
              textDecoration: 'none',
              background: 'linear-gradient(135deg, #2563eb, #4f46e5)',
              color: '#ffffff',
              padding: '0.7rem 1.25rem',
              borderRadius: 'var(--radius-md)',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem',
              fontWeight: 600,
              boxShadow: '0 6px 18px rgba(37, 99, 235, 0.3)'
            }}
            className="hover-lift"
          >
            <MessageSquare size={16} /> Apply Leave in AI Assistant
          </Link>
        </div>
      </div>

      {/* RBAC Read-Only Governance Notice */}
      <div style={{
        display: 'flex',
        alignItems: 'center',
        gap: '0.85rem',
        padding: '0.95rem 1.25rem',
        borderRadius: 'var(--radius-md)',
        background: isLight ? 'rgba(245, 158, 11, 0.08)' : 'rgba(245, 158, 11, 0.12)',
        border: '1px solid rgba(245, 158, 11, 0.3)',
        color: isLight ? '#92400e' : '#fcd34d',
        fontSize: '0.88rem',
        fontWeight: 500
      }}>
        <ShieldCheck size={18} style={{ flexShrink: 0 }} />
        <span>
          <strong>Role Separation Enforced:</strong> You can view and track your applied leave requests here,
          but approval or rejection is restricted exclusively to <strong>HR Managers</strong> and <strong>System Administrators</strong>.
        </span>
      </div>

      {/* Quick Leave Application Card */}
      <form
        onSubmit={handleDirectApply}
        style={{
          background: cardSurface,
          border: cardBorder,
          borderRadius: 'var(--radius-lg)',
          padding: '1.25rem 1.4rem',
          display: 'flex',
          flexDirection: 'column',
          gap: '0.9rem',
          boxShadow: isLight ? '0 4px 16px rgba(15, 23, 42, 0.04)' : 'var(--panel-shadow)'
        }}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.75rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem' }}>
            <PlusCircle size={18} color="#2563eb" />
            <h2 style={{ margin: 0, fontSize: '1.05rem', fontWeight: 700, color: isLight ? '#0f172a' : '#fff' }}>
              Quick Apply for Leave
            </h2>
          </div>
          <span style={{
            fontSize: '0.76rem',
            fontWeight: 700,
            padding: '0.25rem 0.7rem',
            borderRadius: 'var(--radius-full)',
            background: Number(daysInput) <= 2 ? 'rgba(16, 185, 129, 0.14)' : 'rgba(245, 158, 11, 0.14)',
            color: Number(daysInput) <= 2 ? (isLight ? '#047857' : '#34d399') : (isLight ? '#b45309' : '#fbbf24'),
            border: Number(daysInput) <= 2 ? '1px solid rgba(16, 185, 129, 0.35)' : '1px solid rgba(245, 158, 11, 0.35)'
          }}>
            {Number(daysInput) <= 2
              ? '≤ 2 Days: Auto-Approved Immediately'
              : '3+ Days: Sent to HR Manager (HITL Approval)'}
          </span>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'minmax(130px, 180px) 1fr auto', gap: '0.75rem', alignItems: 'center' }}>
          <input
            type="number"
            min="1"
            max="30"
            value={daysInput}
            onChange={(e) => setDaysInput(e.target.value)}
            placeholder="Days"
            required
            style={{
              padding: '0.72rem 0.9rem',
              borderRadius: 'var(--radius-md)',
              border: cardBorder,
              background: isLight ? '#f8fafc' : 'var(--bg-card)',
              color: isLight ? '#0f172a' : 'var(--text-main)',
              fontWeight: 600
            }}
          />
          <input
            type="text"
            value={reasonInput}
            onChange={(e) => setReasonInput(e.target.value)}
            placeholder="Reason (e.g., Family vacation, Medical appointment, Personal)"
            required
            style={{
              padding: '0.72rem 0.9rem',
              borderRadius: 'var(--radius-md)',
              border: cardBorder,
              background: isLight ? '#f8fafc' : 'var(--bg-card)',
              color: isLight ? '#0f172a' : 'var(--text-main)'
            }}
          />
          <button
            type="submit"
            disabled={submitting}
            style={{
              background: 'linear-gradient(135deg, #2563eb, #4f46e5)',
              color: '#fff',
              border: 'none',
              padding: '0.74rem 1.35rem',
              borderRadius: 'var(--radius-md)',
              fontWeight: 700,
              cursor: submitting ? 'not-allowed' : 'pointer',
              whiteSpace: 'nowrap'
            }}
            className="hover-lift"
          >
            {submitting ? 'Submitting...' : 'Submit Leave'}
          </button>
        </div>

        {submitNotice && (
          <div style={{
            padding: '0.75rem 1rem',
            borderRadius: 'var(--radius-md)',
            fontSize: '0.86rem',
            fontWeight: 600,
            background: submitNotice.type === 'approved'
              ? 'rgba(16, 185, 129, 0.14)'
              : submitNotice.type === 'error'
              ? 'rgba(239, 68, 68, 0.14)'
              : 'rgba(245, 158, 11, 0.14)',
            border: submitNotice.type === 'approved'
              ? '1px solid rgba(16, 185, 129, 0.4)'
              : submitNotice.type === 'error'
              ? '1px solid rgba(239, 68, 68, 0.4)'
              : '1px solid rgba(245, 158, 11, 0.4)',
            color: submitNotice.type === 'approved'
              ? (isLight ? '#047857' : '#34d399')
              : submitNotice.type === 'error'
              ? '#ef4444'
              : (isLight ? '#b45309' : '#fbbf24')
          }}>
            {submitNotice.message}
          </div>
        )}
      </form>

      {/* KPI Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1.1rem' }}>
        {[
          { label: 'Remaining Leave Balance', value: employee ? `${employee.leave_balance} Days` : '—', color: '#3b82f6' },
          { label: 'Total Applied Leaves', value: leaves.length, color: '#6366f1' },
          { label: 'Pending HR Approval', value: pendingCount, color: '#f59e0b' },
          { label: 'Approved Leaves', value: approvedCount, color: '#10b981' },
          { label: 'Rejected Leaves', value: rejectedCount, color: '#ef4444' }
        ].map((stat, idx) => (
          <div
            key={idx}
            style={{
              background: cardSurface,
              border: cardBorder,
              borderRadius: 'var(--radius-lg)',
              padding: '1.25rem 1.4rem',
              boxShadow: isLight ? '0 4px 16px rgba(15, 23, 42, 0.04)' : 'var(--panel-shadow)'
            }}
          >
            <div style={{ fontSize: '0.82rem', color: isLight ? '#64748b' : 'var(--text-muted)', fontWeight: 600, marginBottom: '0.4rem' }}>
              {stat.label}
            </div>
            <div style={{ fontSize: '1.75rem', fontWeight: 800, color: stat.color }}>
              {stat.value}
            </div>
          </div>
        ))}
      </div>

      {/* Statistical Graphs Based on Leave Reasons */}
      <LeaveReasonCharts
        data={groupLeavesByReason(leaves)}
        titlePrefix="My Applied Leaves"
        loading={loading}
      />

      {/* Filter Tabs */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.75rem' }}>
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          {['All', 'Pending', 'Approved', 'Rejected'].map((tab) => {
            const active = statusFilter === tab;
            return (
              <button
                key={tab}
                onClick={() => setStatusFilter(tab)}
                style={{
                  padding: '0.5rem 1rem',
                  borderRadius: 'var(--radius-full)',
                  border: active ? '1px solid #2563eb' : cardBorder,
                  background: active ? '#2563eb' : cardSurface,
                  color: active ? '#ffffff' : (isLight ? '#334155' : 'var(--text-main)'),
                  fontWeight: 600,
                  fontSize: '0.84rem',
                  cursor: 'pointer'
                }}
              >
                {tab === 'Pending' ? 'Pending Approval' : tab}
              </button>
            );
          })}
        </div>
        <span style={{ fontSize: '0.82rem', color: isLight ? '#64748b' : 'var(--text-muted)', fontWeight: 600 }}>
          Showing {filteredLeaves.length} of {leaves.length} leave requests
        </span>
      </div>

      {/* Leaves Table */}
      <div style={{
        background: cardSurface,
        border: cardBorder,
        borderRadius: 'var(--radius-lg)',
        overflow: 'hidden',
        boxShadow: isLight ? '0 8px 24px rgba(15, 23, 42, 0.05)' : 'var(--panel-shadow)'
      }}>
        {error ? (
          <div style={{ padding: '2.5rem', textAlign: 'center', color: '#ef4444', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '0.5rem' }}>
            <AlertCircle size={26} />
            <strong>{error}</strong>
          </div>
        ) : (
          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '0.9rem' }}>
              <thead>
                <tr style={{
                  borderBottom: cardBorder,
                  background: isLight ? '#f8fafc' : 'rgba(255, 255, 255, 0.03)',
                  color: isLight ? '#475569' : 'var(--text-muted)'
                }}>
                  <th style={{ padding: '1rem 1.25rem', fontWeight: 700 }}>Request</th>
                  <th style={{ padding: '1rem 1.25rem', fontWeight: 700 }}>Duration</th>
                  <th style={{ padding: '1rem 1.25rem', fontWeight: 700 }}>Dates</th>
                  <th style={{ padding: '1rem 1.25rem', fontWeight: 700 }}>Reason</th>
                  <th style={{ padding: '1rem 1.25rem', fontWeight: 700 }}>Status</th>
                  <th style={{ padding: '1rem 1.25rem', fontWeight: 700 }}>HR Decision</th>
                </tr>
              </thead>
              <tbody>
                {loading ? (
                  <tr>
                    <td colSpan="6" style={{ padding: '3rem', textAlign: 'center', color: isLight ? '#64748b' : 'var(--text-muted)' }}>
                      Loading your applied leave requests...
                    </td>
                  </tr>
                ) : filteredLeaves.length === 0 ? (
                  <tr>
                    <td colSpan="6" style={{ padding: '3rem', textAlign: 'center', color: isLight ? '#64748b' : 'var(--text-muted)' }}>
                      No leave requests found in this category. Use <strong>My AI Assistant</strong> to submit a leave request.
                    </td>
                  </tr>
                ) : (
                  filteredLeaves.map((leave) => {
                    const badge = getStatusBadge(leave.status);
                    const StatusIcon = badge.icon;
                    return (
                      <tr key={leave.id} style={{ borderBottom: cardBorder }}>
                        <td style={{ padding: '1rem 1.25rem', fontWeight: 700, color: isLight ? '#0f172a' : 'var(--text-main)' }}>
                          <div>
                            Leave #{leave.id}
                            {leave.employee_id ? (
                              <span style={{ marginLeft: '0.5rem', fontSize: '0.72rem', fontWeight: 600, color: isLight ? '#64748b' : 'var(--text-muted)' }}>
                                (Emp #{leave.employee_id})
                              </span>
                            ) : null}
                          </div>
                          {leave.applied_at && (
                            <div style={{ fontSize: '0.73rem', fontWeight: 500, color: isLight ? '#64748b' : 'var(--text-muted)', marginTop: '0.2rem' }}>
                              Applied: {leave.applied_at}
                            </div>
                          )}
                        </td>
                        <td style={{ padding: '1rem 1.25rem', fontWeight: 600, color: isLight ? '#334155' : 'var(--text-main)' }}>
                          {leave.days} {leave.days === 1 ? 'Day' : 'Days'}
                        </td>
                        <td style={{ padding: '1rem 1.25rem', color: isLight ? '#475569' : 'var(--text-muted)', whiteSpace: 'nowrap' }}>
                          <span style={{ display: 'inline-flex', alignItems: 'center', gap: '0.4rem' }}>
                            <Calendar size={14} /> {leave.start_date} – {leave.end_date}
                          </span>
                        </td>
                        <td style={{ padding: '1rem 1.25rem', color: isLight ? '#0f172a' : 'var(--text-main)' }}>
                          {leave.reason}
                        </td>
                        <td style={{ padding: '1rem 1.25rem' }}>
                          <span style={{
                            display: 'inline-flex',
                            alignItems: 'center',
                            gap: '0.4rem',
                            padding: '0.32rem 0.75rem',
                            borderRadius: 'var(--radius-full)',
                            background: badge.bg,
                            border: `1px solid ${badge.border}`,
                            color: badge.color,
                            fontSize: '0.78rem',
                            fontWeight: 700
                          }}>
                            <StatusIcon size={13} /> {leave.status}
                          </span>
                        </td>
                        <td style={{ padding: '1rem 1.25rem', fontSize: '0.82rem', color: isLight ? '#64748b' : 'var(--text-muted)' }}>
                          {leave.reviewer_name ? (
                            <div>
                              <div>Reviewed by <strong>{leave.reviewer_name}</strong></div>
                              {leave.reviewed_at && (
                                <div style={{ fontSize: '0.73rem', marginTop: '0.15rem' }}>{leave.reviewed_at}</div>
                              )}
                            </div>
                          ) : isPendingStatus(leave.status) ? (
                            <span style={{ display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}>
                              <Lock size={12} /> Awaiting HR Manager
                            </span>
                          ) : (leave.status || '').toLowerCase() === 'approved' ? (
                            <span style={{ color: isLight ? '#047857' : '#34d399', fontWeight: 600 }}>
                              Auto-Approved (≤ 2 Days Policy)
                            </span>
                          ) : (
                            <span>Processed ({leave.status})</span>
                          )}
                        </td>
                      </tr>
                    );
                  })
                )}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
