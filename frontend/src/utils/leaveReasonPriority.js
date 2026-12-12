const STORAGE_KEY = 'enterprise_hr_important_reasons';

export function normalizeLeaveReason(raw = '') {
  const txt = String(raw || '').trim().toLowerCase();
  if (!txt) return 'Other';
  if (/(sick|medical|fever|doctor|hospital|illness|health|surgical|surgery)/.test(txt)) return 'Medical / Sick';
  if (/(vacation|family|holiday|trip|travel|marriage|wedding)/.test(txt)) return 'Vacation / Family';
  if (/(conference|training|study|exam|workshop)/.test(txt)) return 'Conference / Study';
  if (/(personal|casual|emergency|rest|burnout)/.test(txt)) return 'Personal / Casual';
  if (/(maternity|paternity|parental)/.test(txt)) return 'Parental Leave';
  if (/(bereavement|compassionate)/.test(txt)) return 'Bereavement';
  return String(raw).trim();
}

export function extractApprovalReason(item) {
  if (item?.reason) return item.reason;
  if ((item?.category || '').toLowerCase() !== 'hr') {
    return item?.category || 'General';
  }
  const desc = item?.description || '';
  const match = desc.match(/Reason:\s*([^.]+)/i);
  const raw = match ? match[1].trim() : `${item?.title || ''} ${desc}`;
  return normalizeLeaveReason(raw);
}

export function getImportantReasons() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function saveImportantReasons(reasons) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(reasons));
    window.dispatchEvent(new CustomEvent('hr-reason-priority-updated', { detail: reasons }));
  } catch {
    // ignore storage errors
  }
}

export function toggleImportantReason(reason) {
  const current = getImportantReasons();
  const next = current.includes(reason)
    ? current.filter((r) => r !== reason)
    : [...current, reason];
  saveImportantReasons(next);
  return next;
}

export function setTopPriorityReason(reason) {
  if (!reason) return getImportantReasons();
  const current = getImportantReasons().filter((r) => r !== reason);
  const next = [reason, ...current];
  saveImportantReasons(next);
  return next;
}

export function clearImportantReasons() {
  saveImportantReasons([]);
  return [];
}

export function extractApprovalDays(item) {
  const txt = `${item?.impact || ''} ${item?.description || ''} ${item?.title || ''}`;
  const match = txt.match(/(\d+)\s*days?/i);
  return match ? Number(match[1]) : 1;
}

export function buildReasonStatsFromApprovals(items = []) {
  const map = {};
  items.forEach((item) => {
    const reason = extractApprovalReason(item);
    if (!map[reason]) {
      map[reason] = { reason, count: 0, total_days: 0, approved: 0, pending: 0, rejected: 0 };
    }
    const b = map[reason];
    b.count += 1;
    b.total_days += extractApprovalDays(item);
    const st = (item?.status || '').toLowerCase();
    if (st === 'approved') b.approved += 1;
    else if (st === 'rejected') b.rejected += 1;
    else b.pending += 1;
  });
  return Object.values(map).sort((a, b) => (b.count - a.count) || (b.total_days - a.total_days));
}

export function sortReasonStatsByPriority(stats = [], importantReasons = []) {
  return [...stats].sort((a, b) => {
    const aIdx = importantReasons.indexOf(a.reason);
    const bIdx = importantReasons.indexOf(b.reason);
    const aImp = aIdx !== -1;
    const bImp = bIdx !== -1;
    if (aImp !== bImp) return aImp ? -1 : 1;
    if (aImp && bImp) return aIdx - bIdx;
    return (b.count - a.count) || (b.total_days - a.total_days) || a.reason.localeCompare(b.reason);
  });
}

/**
 * Groups items by normalized reason and orders groups so any reason marked as
 * Important by HR appears at the top in priority order, and all other reasons appear below them.
 */
export function groupAndSortByReason(items = [], importantReasons = []) {
  const groupsMap = {};
  items.forEach((item) => {
    const reason = extractApprovalReason(item);
    const priorityIndex = importantReasons.indexOf(reason);
    if (!groupsMap[reason]) {
      groupsMap[reason] = {
        reason,
        isImportant: priorityIndex !== -1,
        priorityRank: priorityIndex !== -1 ? priorityIndex + 1 : null,
        items: [],
      };
    }
    groupsMap[reason].items.push(item);
  });

  const statusRank = (status = '') => {
    const s = status.toLowerCase();
    if (s === 'pending' || s === 'pending approval') return 0;
    if (s === 'approved') return 1;
    return 2;
  };

  const groups = Object.values(groupsMap);
  groups.forEach((g) => {
    g.items.sort((a, b) => {
      const sDiff = statusRank(a.status) - statusRank(b.status);
      if (sDiff !== 0) return sDiff;
      return extractApprovalDays(b) - extractApprovalDays(a);
    });
  });

  groups.sort((a, b) => {
    if (a.isImportant !== b.isImportant) return a.isImportant ? -1 : 1;
    if (a.isImportant && b.isImportant) {
      return a.priorityRank - b.priorityRank;
    }
    return b.items.length - a.items.length || a.reason.localeCompare(b.reason);
  });

  return groups;
}
