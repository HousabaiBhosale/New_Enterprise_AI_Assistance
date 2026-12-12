import { useState, useEffect } from 'react';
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
import { BarChart3, PieChart } from 'lucide-react';
import { useTheme } from '../../context/ThemeContext';
import { getImportantReasons, sortReasonStatsByPriority } from '../../utils/leaveReasonPriority';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
);

const PALETTE = [
  '#a855f7',
  '#3b82f6',
  '#10b981',
  '#f59e0b',
  '#ec4899',
  '#0ea5e9',
  '#6366f1',
];

export function groupLeavesByReason(leaves = []) {
  const map = {};
  leaves.forEach((l) => {
    const raw = (l.reason || '').trim().toLowerCase();
    let label = 'Other';
    if (raw) {
      if (/(sick|medical|fever|doctor|hospital|illness|health)/.test(raw)) label = 'Medical / Sick';
      else if (/(vacation|family|holiday|trip|travel|marriage|wedding)/.test(raw)) label = 'Vacation / Family';
      else if (/(conference|training|study|exam|workshop)/.test(raw)) label = 'Conference / Study';
      else if (/(personal|casual|emergency|rest|burnout)/.test(raw)) label = 'Personal / Casual';
      else if (/(maternity|paternity|parental)/.test(raw)) label = 'Parental Leave';
      else if (/(bereavement|compassionate)/.test(raw)) label = 'Bereavement';
      else label = (l.reason || 'Other').trim();
    }

    if (!map[label]) {
      map[label] = { reason: label, count: 0, total_days: 0, approved: 0, pending: 0, rejected: 0 };
    }
    const b = map[label];
    b.count += 1;
    b.total_days += Number(l.days || 1);
    const st = (l.status || '').toLowerCase();
    if (st === 'approved') b.approved += 1;
    else if (st === 'rejected') b.rejected += 1;
    else b.pending += 1;
  });

  return Object.values(map).sort((a, b) => (b.count - a.count) || (b.total_days - a.total_days));
}

export default function LeaveReasonCharts({
  data = [],
  titlePrefix = 'Workforce Leave',
  loading = false,
  importantReasons = null,
}) {
  const { isLight } = useTheme();
  const [storedImportant, setStoredImportant] = useState(() => getImportantReasons());

  useEffect(() => {
    const syncPriority = () => setStoredImportant(getImportantReasons());
    window.addEventListener('hr-reason-priority-updated', syncPriority);
    return () => window.removeEventListener('hr-reason-priority-updated', syncPriority);
  }, []);

  const activeImportant = importantReasons ?? storedImportant;
  const sortedData = sortReasonStatsByPriority(data, activeImportant);

  const textColor = isLight ? '#334155' : '#94a3b8';
  const gridColor = isLight ? 'rgba(15, 23, 42, 0.06)' : 'rgba(255, 255, 255, 0.06)';

  const tooltipStyle = {
    backgroundColor: isLight ? 'rgba(255, 255, 255, 0.98)' : 'rgba(15, 23, 42, 0.94)',
    titleColor: isLight ? '#0f172a' : '#f8fafc',
    bodyColor: isLight ? '#475569' : '#cbd5e1',
    borderColor: isLight ? 'rgba(203, 213, 225, 0.9)' : 'rgba(148, 163, 184, 0.25)',
    borderWidth: 1,
    padding: 10,
  };

  const labels = sortedData.map((d) => {
    const rank = activeImportant.indexOf(d.reason);
    return rank !== -1 ? `★ #${rank + 1} ${d.reason}` : d.reason;
  });
  const totalRequests = sortedData.reduce((sum, d) => sum + Number(d.count || 0), 0);
  const totalDays = sortedData.reduce((sum, d) => sum + Number(d.total_days || 0), 0);
  const topReason = sortedData[0]?.reason || 'N/A';

  const barData = {
    labels,
    datasets: [
      {
        label: 'Approved',
        data: sortedData.map((d) => d.approved || 0),
        backgroundColor: 'rgba(16, 185, 129, 0.85)',
        borderRadius: 6,
        maxBarThickness: 38,
      },
      {
        label: 'Pending',
        data: sortedData.map((d) => d.pending || 0),
        backgroundColor: 'rgba(245, 158, 11, 0.85)',
        borderRadius: 6,
        maxBarThickness: 38,
      },
      {
        label: 'Rejected',
        data: sortedData.map((d) => d.rejected || 0),
        backgroundColor: 'rgba(239, 68, 68, 0.85)',
        borderRadius: 6,
        maxBarThickness: 38,
      },
    ],
  };

  const barOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'top',
        labels: { color: textColor, boxWidth: 12, font: { size: 12, weight: 600 } },
      },
      tooltip: {
        ...tooltipStyle,
        callbacks: {
          afterBody: (items) => {
            const idx = items[0]?.dataIndex;
            const row = idx !== undefined ? sortedData[idx] : null;
            return row ? `Total: ${row.count} request(s) • ${row.total_days} day(s)` : '';
          },
        },
      },
    },
    scales: {
      x: { stacked: true, grid: { display: false }, ticks: { color: textColor } },
      y: { stacked: true, beginAtZero: true, grid: { color: gridColor }, ticks: { color: textColor, stepSize: 1 } },
    },
  };

  const doughnutData = {
    labels,
    datasets: [
      {
        label: 'Total Days',
        data: sortedData.map((d) => d.total_days || 0),
        backgroundColor: sortedData.map((_, i) => PALETTE[i % PALETTE.length]),
        borderColor: isLight ? '#ffffff' : '#0f172a',
        borderWidth: 2,
      },
    ],
  };

  const doughnutOptions = {
    responsive: true,
    maintainAspectRatio: false,
    cutout: '60%',
    plugins: {
      legend: {
        position: 'right',
        labels: { color: textColor, boxWidth: 12, padding: 12, font: { size: 12, weight: 600 } },
      },
      tooltip: {
        ...tooltipStyle,
        callbacks: {
          label: (ctx) => {
            const row = sortedData[ctx.dataIndex];
            const pct = totalDays > 0 ? ((Number(row?.total_days || 0) / totalDays) * 100).toFixed(1) : '0.0';
            return ` ${row?.reason}: ${row?.total_days} days (${row?.count} req, ${pct}%)`;
          },
        },
      },
    },
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '0.75rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem' }}>
          <BarChart3 size={20} color="#a855f7" />
          <h2 style={{ fontSize: '1.2rem', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>
            {titlePrefix} Analytics by Reason
          </h2>
        </div>
        <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          <span style={{ fontSize: '0.75rem', fontWeight: 700, padding: '0.25rem 0.65rem', borderRadius: '999px', background: 'rgba(168, 85, 247, 0.14)', color: '#a855f7', border: '1px solid rgba(168, 85, 247, 0.35)' }}>
            {totalRequests} Requests • {totalDays} Total Days
          </span>
          <span style={{ fontSize: '0.75rem', fontWeight: 700, padding: '0.25rem 0.65rem', borderRadius: '999px', background: 'rgba(16, 185, 129, 0.14)', color: '#10b981', border: '1px solid rgba(16, 185, 129, 0.35)' }}>
            {activeImportant.length > 0 ? `Priority #1: ${topReason}` : `Top Reason: ${topReason}`}
          </span>
        </div>
      </div>

      {loading ? (
        <div style={{ padding: '2rem', textAlign: 'center', background: 'var(--bg-dark)', border: '1px solid var(--border-color)', borderRadius: 'var(--radius-lg)', color: 'var(--text-muted)' }}>
          Loading leave reason statistics...
        </div>
      ) : sortedData.length === 0 ? (
        <div style={{ padding: '2rem', textAlign: 'center', background: 'var(--bg-dark)', border: '1px dashed var(--border-color)', borderRadius: 'var(--radius-lg)', color: 'var(--text-muted)' }}>
          No leave requests recorded yet to plot by reason.
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(340px, 1fr))', gap: '1.5rem' }}>
          {/* Stacked Bar Chart: Requests & Approval Status per Reason */}
          <div style={{ background: 'var(--bg-dark)', border: '1px solid var(--border-color)', borderRadius: 'var(--radius-lg)', padding: '1.35rem 1.5rem', boxShadow: isLight ? '0 6px 20px rgba(15, 23, 42, 0.04)' : 'var(--panel-shadow)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.9rem' }}>
              <span style={{ fontWeight: 700, fontSize: '0.98rem', color: 'var(--text-main)' }}>
                Leave Count & Status by Reason
              </span>
              <span style={{ fontSize: '0.72rem', fontWeight: 600, color: 'var(--text-muted)' }}>Stacked Count</span>
            </div>
            <div style={{ position: 'relative', height: '240px', width: '100%' }}>
              <Bar
                key={`bar-${activeImportant.join('|')}-${labels.join('|')}`}
                data={barData}
                options={barOptions}
              />
            </div>
          </div>

          {/* Doughnut Chart: Total Leave Days Share by Reason */}
          <div style={{ background: 'var(--bg-dark)', border: '1px solid var(--border-color)', borderRadius: 'var(--radius-lg)', padding: '1.35rem 1.5rem', boxShadow: isLight ? '0 6px 20px rgba(15, 23, 42, 0.04)' : 'var(--panel-shadow)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.9rem' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem' }}>
                <PieChart size={16} color="#3b82f6" />
                <span style={{ fontWeight: 700, fontSize: '0.98rem', color: 'var(--text-main)' }}>
                  Total Leave Days Share (%)
                </span>
              </div>
              <span style={{ fontSize: '0.72rem', fontWeight: 600, color: 'var(--text-muted)' }}>Days Distribution</span>
            </div>
            <div style={{ position: 'relative', height: '240px', width: '100%' }}>
              <Doughnut
                key={`doughnut-${activeImportant.join('|')}-${labels.join('|')}`}
                data={doughnutData}
                options={doughnutOptions}
              />
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
