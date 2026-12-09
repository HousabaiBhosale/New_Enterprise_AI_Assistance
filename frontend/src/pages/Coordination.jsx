import React, { useState, useEffect } from 'react';
import { 
    Inbox, Send, MoreVertical, Users, TrendingUp, HelpCircle, 
    Shield, CheckCircle, Clock, AlertTriangle, Filter, Plus, 
    ArrowRight, MessageSquare, Bot, Sparkles, CheckSquare
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useCoordination } from '../context/CoordinationContext';
import { useTheme } from '../context/ThemeContext';

export default function Coordination() {
    const { isLight } = useTheme();
    const { user } = useAuth();
    const { threads, addThread, addMessageToThread, updateThreadStatus } = useCoordination();

    const userRole = (user?.role || 'admin').toLowerCase();
    const isAdmin = userRole === 'admin';
    const isEmployee = userRole === 'employee';
    const roleDisplay = user?.role ? user.role.toUpperCase() : 'ADMIN';

    // Department filter: Admin and employee can see all or filter; others default to their dept
    const [selectedDept, setSelectedDept] = useState('all');
    const [searchQuery, setSearchQuery] = useState('');
    const [showNewModal, setShowNewModal] = useState(false);
    const [newTitle, setNewTitle] = useState('');
    const [newDept, setNewDept] = useState('hr');
    const [newPriority, setNewPriority] = useState('High');
    const [newPreview, setNewPreview] = useState('');

    // Filter threads
    const filteredThreads = threads.filter(t => {
        // If not admin and not employee, restrict to user's assigned department
        if (!isAdmin && !isEmployee && t.dept.toLowerCase() !== userRole) {
            return false;
        }
        // Department tab filter
        if (selectedDept !== 'all' && t.dept.toLowerCase() !== selectedDept.toLowerCase()) {
            return false;
        }
        // Search filter
        if (searchQuery.trim()) {
            const query = searchQuery.toLowerCase();
            return t.title.toLowerCase().includes(query) || t.preview.toLowerCase().includes(query) || t.dept.toLowerCase().includes(query);
        }
        return true;
    });

    const [activeThreadId, setActiveThreadId] = useState(threads.length > 0 ? threads[0].id : null);
    const activeThread = threads.find(t => t.id === activeThreadId) || (filteredThreads.length > 0 ? filteredThreads[0] : null);

    // Sync active thread when filter changes
    useEffect(() => {
        if (filteredThreads.length > 0 && !filteredThreads.find(t => t.id === activeThreadId)) {
            setActiveThreadId(filteredThreads[0].id);
        }
    }, [selectedDept, searchQuery, threads]);

    const [input, setInput] = useState('');

    const handleSendMessage = () => {
        if (!input.trim() || !activeThread) return;
        addMessageToThread(
            activeThread.id, 
            input.trim(), 
            isAdmin ? 'System Administrator' : (user?.name || 'You'), 
            true, 
            isAdmin ? 'Admin' : (userRole.toUpperCase())
        );
        setInput('');
    };

    const handleCreateThread = (e) => {
        e.preventDefault();
        if (!newTitle.trim() || !newPreview.trim()) return;
        const created = addThread(newDept, newTitle.trim(), newPreview.trim(), newPriority);
        setShowNewModal(false);
        setNewTitle('');
        setNewPreview('');
        if (created) {
            setActiveThreadId(created.id);
        }
    };

    const getDeptBadge = (dept) => {
        switch (dept.toLowerCase()) {
            case 'hr': return { bg: 'rgba(168, 85, 247, 0.15)', border: 'rgba(168, 85, 247, 0.35)', color: '#a855f7', label: 'HR & People' };
            case 'sales': return { bg: 'rgba(16, 185, 129, 0.15)', border: 'rgba(16, 185, 129, 0.35)', color: '#10b981', label: 'Sales & Revenue' };
            case 'support': return { bg: 'rgba(14, 165, 233, 0.15)', border: 'rgba(14, 165, 233, 0.35)', color: '#0ea5e9', label: 'IT Support' };
            case 'admin': return { bg: 'rgba(239, 68, 68, 0.15)', border: 'rgba(239, 68, 68, 0.35)', color: '#ef4444', label: 'Governance' };
            default: return { bg: 'rgba(99, 102, 241, 0.15)', border: 'rgba(99, 102, 241, 0.35)', color: '#6366f1', label: dept.toUpperCase() };
        }
    };

    const getStatusBadge = (status) => {
        switch (status?.toLowerCase()) {
            case 'active': return { bg: 'rgba(16, 185, 129, 0.18)', color: '#10b981', border: 'rgba(16, 185, 129, 0.4)' };
            case 'under review': return { bg: 'rgba(245, 158, 11, 0.18)', color: '#f59e0b', border: 'rgba(245, 158, 11, 0.4)' };
            case 'resolved':
            case 'closed': return { bg: 'rgba(59, 130, 246, 0.18)', color: '#3b82f6', border: 'rgba(59, 130, 246, 0.4)' };
            default: return { bg: 'rgba(255,255,255,0.08)', color: 'var(--text-muted)', border: 'var(--border-color)' };
        }
    };

    return (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem', height: '100%' }}>
            {/* Header Banner */}
            <header style={{ 
                display: 'flex', 
                justifyContent: 'space-between', 
                alignItems: 'center', 
                flexWrap: 'wrap', 
                gap: '1rem',
                background: isLight 
                    ? 'linear-gradient(135deg, rgba(238, 242, 255, 0.95) 0%, rgba(245, 243, 255, 0.9) 100%)' 
                    : 'linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(168, 85, 247, 0.12) 100%)',
                padding: '1.5rem 1.75rem',
                borderRadius: 'var(--radius-lg)',
                border: isLight ? '1px solid rgba(99, 102, 241, 0.25)' : '1px solid rgba(99, 102, 241, 0.3)',
                boxShadow: isLight ? '0 10px 25px -5px rgba(99, 102, 241, 0.08)' : 'var(--panel-shadow)'
            }}>
                <div>
                    <div style={{ display: 'inline-flex', alignItems: 'center', gap: '0.45rem', padding: '0.25rem 0.75rem', borderRadius: 'var(--radius-full)', background: 'rgba(99, 102, 241, 0.18)', color: 'var(--primary-color)', fontSize: '0.78rem', fontWeight: 700, marginBottom: '0.4rem' }}>
                        <Sparkles size={13} /> Multi-Agent Inter-Departmental Coordination
                    </div>
                    <h1 style={{ fontSize: '1.85rem', fontWeight: '800', margin: '0 0 0.3rem 0', color: isLight ? '#0f172a' : '#fff', letterSpacing: '-0.3px' }}>
                        Coordination Hub
                    </h1>
                    <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem', margin: 0 }}>
                        Cross-departmental task routing, supervisor escalation channels, and active issue tracking. Overseeing as: <b style={{ color: 'var(--primary-color)' }}>{roleDisplay}</b>
                    </p>
                </div>
                <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'center' }}>
                    <div style={{ background: isLight ? '#ffffff' : 'rgba(2, 6, 23, 0.75)', border: '1px solid rgba(16, 185, 129, 0.35)', padding: '0.55rem 0.95rem', borderRadius: 'var(--radius-md)', display: 'flex', alignItems: 'center', gap: '0.45rem', fontSize: '0.82rem', fontWeight: 700, color: '#10b981' }}>
                        <span style={{ width: '8px', height: '8px', borderRadius: '50%', background: '#10b981', boxShadow: '0 0 8px #10b981' }}></span>
                        {threads.filter(t => t.status === 'Active').length} Active Channels
                    </div>
                    <button 
                        onClick={() => setShowNewModal(true)}
                        style={{ 
                            background: 'var(--primary-color)', 
                            color: 'white', 
                            border: 'none', 
                            padding: '0.65rem 1.25rem', 
                            borderRadius: 'var(--radius-md)', 
                            fontWeight: 700, 
                            fontSize: '0.88rem',
                            cursor: 'pointer', 
                            display: 'flex', 
                            alignItems: 'center', 
                            gap: '0.4rem',
                            boxShadow: 'var(--accent-glow)' 
                        }} 
                        className="hover-lift"
                    >
                        <Plus size={16} /> New Coordination Channel
                    </button>
                </div>
            </header>

            {/* Main Layout Grid */}
            <div style={{ display: 'flex', flex: 1, gap: '1.5rem', height: 'calc(100vh - 270px)', minHeight: '520px', overflow: 'hidden' }}>
                {/* Inbox Sidebar */}
                <div style={{ 
                    width: '380px', 
                    background: 'var(--bg-dark)', 
                    border: '1px solid var(--border-color)', 
                    borderRadius: 'var(--radius-lg)', 
                    padding: '1.1rem', 
                    display: 'flex', 
                    flexDirection: 'column', 
                    gap: '0.85rem',
                    boxShadow: 'var(--panel-shadow)',
                    overflow: 'hidden'
                }}>
                    {/* Department Filter Tabs */}
                    <div style={{ display: 'flex', gap: '0.4rem', overflowX: 'auto', paddingBottom: '0.2rem' }}>
                        {[
                            { id: 'all', label: 'All' },
                            { id: 'hr', label: 'HR' },
                            { id: 'sales', label: 'Sales' },
                            { id: 'support', label: 'Support' },
                            { id: 'admin', label: 'Gov' }
                        ].map(tab => (
                            <button
                                key={tab.id}
                                onClick={() => setSelectedDept(tab.id)}
                                style={{
                                    padding: '0.35rem 0.75rem',
                                    borderRadius: 'var(--radius-full)',
                                    border: selectedDept === tab.id ? '1px solid var(--primary-color)' : '1px solid var(--border-color)',
                                    background: selectedDept === tab.id ? 'var(--primary-color)' : (isLight ? '#ffffff' : 'rgba(255,255,255,0.03)'),
                                    color: selectedDept === tab.id ? '#ffffff' : 'var(--text-muted)',
                                    fontSize: '0.78rem',
                                    fontWeight: 700,
                                    cursor: 'pointer',
                                    whiteSpace: 'nowrap',
                                    transition: 'all 0.15s'
                                }}
                            >
                                {tab.label}
                            </button>
                        ))}
                    </div>

                    {/* Search Input */}
                    <input 
                        type="text" 
                        placeholder="Search active channels..." 
                        value={searchQuery}
                        onChange={e => setSearchQuery(e.target.value)}
                        style={{
                            width: '100%',
                            padding: '0.65rem 0.95rem',
                            background: isLight ? '#ffffff' : 'rgba(2, 6, 23, 0.6)',
                            border: isLight ? '1px solid rgba(203, 213, 225, 0.9)' : '1px solid var(--border-color)',
                            borderRadius: 'var(--radius-md)',
                            color: 'var(--text-main)',
                            fontSize: '0.85rem'
                        }}
                    />

                    {/* Thread List */}
                    <div style={{ flex: 1, overflowY: 'auto', display: 'flex', flexDirection: 'column', gap: '0.65rem', paddingRight: '0.25rem' }}>
                        {filteredThreads.length > 0 ? filteredThreads.map(t => {
                            const deptBadge = getDeptBadge(t.dept);
                            const statusBadge = getStatusBadge(t.status);
                            const isSelected = activeThread?.id === t.id;

                            return (
                                <div
                                    key={t.id}
                                    onClick={() => setActiveThreadId(t.id)}
                                    style={{ 
                                        padding: '0.95rem 1rem', 
                                        border: isSelected ? '1.5px solid var(--primary-color)' : '1px solid var(--border-color)', 
                                        background: isSelected 
                                            ? (isLight ? 'rgba(99, 102, 241, 0.08)' : 'rgba(99, 102, 241, 0.14)') 
                                            : (isLight ? '#ffffff' : 'var(--bg-card)'), 
                                        borderRadius: 'var(--radius-md)', 
                                        cursor: 'pointer', 
                                        display: 'flex', 
                                        flexDirection: 'column', 
                                        gap: '0.5rem',
                                        transition: 'all 0.15s ease',
                                        boxShadow: isSelected ? '0 4px 15px rgba(99, 102, 241, 0.12)' : 'none'
                                    }}
                                    className="hover-lift"
                                >
                                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: '0.5rem' }}>
                                        <span style={{ fontSize: '0.88rem', fontWeight: 700, color: isLight ? '#0f172a' : '#fff', lineHeight: 1.3 }}>{t.title}</span>
                                        <span style={{ fontSize: '0.72rem', color: 'var(--text-muted)', whiteSpace: 'nowrap' }}>{t.time}</span>
                                    </div>
                                    <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)', margin: 0, overflow: 'hidden', textOverflow: 'ellipsis', display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical', lineHeight: 1.4 }}>
                                        {t.preview}
                                    </p>
                                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '0.2rem' }}>
                                        <span style={{ background: deptBadge.bg, color: deptBadge.color, border: `1px solid ${deptBadge.border}`, padding: '0.15rem 0.55rem', borderRadius: '4px', fontSize: '0.7rem', fontWeight: 700 }}>
                                            {deptBadge.label}
                                        </span>
                                        <div style={{ display: 'flex', gap: '0.35rem', alignItems: 'center' }}>
                                            {t.priority && (
                                                <span style={{ fontSize: '0.68rem', fontWeight: 700, color: t.priority === 'Critical' ? '#ef4444' : (t.priority === 'Urgent' ? '#f59e0b' : '#64748b') }}>
                                                    {t.priority}
                                                </span>
                                            )}
                                            <span style={{ background: statusBadge.bg, color: statusBadge.color, border: `1px solid ${statusBadge.border}`, padding: '0.15rem 0.55rem', borderRadius: '10px', fontSize: '0.68rem', fontWeight: 700 }}>
                                                {t.status}
                                            </span>
                                        </div>
                                    </div>
                                </div>
                            );
                        }) : (
                            <div style={{ textAlign: 'center', padding: '2rem 1rem', color: 'var(--text-muted)' }}>
                                <Inbox size={32} style={{ margin: '0 auto 0.75rem auto', opacity: 0.5 }} />
                                <p style={{ fontSize: '0.88rem', margin: 0 }}>No coordination channels match your current filter.</p>
                            </div>
                        )}
                    </div>
                </div>

                {/* Messaging Area */}
                <div style={{ 
                    flex: 1, 
                    background: 'var(--bg-dark)', 
                    border: '1px solid var(--border-color)', 
                    borderRadius: 'var(--radius-lg)', 
                    display: 'flex', 
                    flexDirection: 'column', 
                    overflow: 'hidden',
                    boxShadow: 'var(--panel-shadow)'
                }}>
                    {activeThread ? (
                        <>
                            {/* Chat Header */}
                            <div style={{ 
                                padding: '1.1rem 1.5rem', 
                                borderBottom: isLight ? '1px solid rgba(226, 232, 240, 0.9)' : '1px solid var(--border-color)', 
                                display: 'flex', 
                                justifyContent: 'space-between', 
                                alignItems: 'center', 
                                background: isLight ? '#f8fafc' : 'rgba(2, 6, 23, 0.5)',
                                flexWrap: 'wrap',
                                gap: '0.75rem'
                            }}>
                                <div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.55rem', marginBottom: '0.25rem' }}>
                                        <h3 style={{ fontSize: '1.15rem', fontWeight: 800, margin: 0, color: isLight ? '#0f172a' : '#fff' }}>
                                            {activeThread.title}
                                        </h3>
                                        <span style={{ ...getStatusBadge(activeThread.status), padding: '0.15rem 0.6rem', borderRadius: '12px', fontSize: '0.72rem', fontWeight: 700 }}>
                                            {activeThread.status}
                                        </span>
                                    </div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', fontSize: '0.8rem', color: 'var(--text-muted)' }}>
                                        <span>Department: <b style={{ color: getDeptBadge(activeThread.dept).color }}>{getDeptBadge(activeThread.dept).label}</b></span>
                                        <span>•</span>
                                        <span>Agent: <b style={{ color: 'var(--text-main)' }}>{activeThread.agent || 'Domain Worker'}</b></span>
                                        <span>•</span>
                                        <span>Orchestrator: <b style={{ color: 'var(--primary-color)' }}>{activeThread.coordinator || 'LangGraph Supervisor'}</b></span>
                                    </div>
                                </div>

                                {/* Status Switcher */}
                                <div style={{ display: 'flex', gap: '0.4rem', alignItems: 'center' }}>
                                    <button 
                                        onClick={() => updateThreadStatus(activeThread.id, 'Active')}
                                        style={{ padding: '0.35rem 0.65rem', borderRadius: '6px', fontSize: '0.75rem', fontWeight: 700, border: '1px solid rgba(16, 185, 129, 0.35)', background: activeThread.status === 'Active' ? '#10b981' : 'transparent', color: activeThread.status === 'Active' ? '#fff' : '#10b981', cursor: 'pointer' }}
                                    >
                                        Active
                                    </button>
                                    <button 
                                        onClick={() => updateThreadStatus(activeThread.id, 'Under Review')}
                                        style={{ padding: '0.35rem 0.65rem', borderRadius: '6px', fontSize: '0.75rem', fontWeight: 700, border: '1px solid rgba(245, 158, 11, 0.35)', background: activeThread.status === 'Under Review' ? '#f59e0b' : 'transparent', color: activeThread.status === 'Under Review' ? '#fff' : '#f59e0b', cursor: 'pointer' }}
                                    >
                                        Review
                                    </button>
                                    <button 
                                        onClick={() => updateThreadStatus(activeThread.id, 'Resolved')}
                                        style={{ padding: '0.35rem 0.65rem', borderRadius: '6px', fontSize: '0.75rem', fontWeight: 700, border: '1px solid rgba(59, 130, 246, 0.35)', background: activeThread.status === 'Resolved' ? '#3b82f6' : 'transparent', color: activeThread.status === 'Resolved' ? '#fff' : '#3b82f6', cursor: 'pointer' }}
                                    >
                                        Resolved
                                    </button>
                                </div>
                            </div>

                            {/* Telemetry Info Strip */}
                            <div style={{ background: isLight ? 'rgba(99, 102, 241, 0.05)' : 'rgba(99, 102, 241, 0.08)', padding: '0.5rem 1.5rem', borderBottom: '1px solid var(--border-color)', display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '0.4rem' }}>
                                    <Bot size={14} color="var(--primary-color)" />
                                    <span>Supervisor Channel ID: <b>coord-{activeThread.id}</b></span>
                                </div>
                                <div style={{ display: 'flex', gap: '1rem' }}>
                                    <span>Model: <b>Qwen-2.5-32B</b></span>
                                    <span>HITL Gate: <b style={{ color: '#10b981' }}>Connected</b></span>
                                </div>
                            </div>

                            {/* Chat Messages Body */}
                            <div style={{ flex: 1, padding: '1.25rem 1.5rem', overflowY: 'auto', display: 'flex', flexDirection: 'column', gap: '0.95rem' }}>
                                {(activeThread.messages || []).map((msg) => {
                                    const isSystem = msg.isSystem;
                                    const isAgent = msg.isAgent;
                                    const isYou = msg.isYou;

                                    return (
                                        <div 
                                            key={msg.id} 
                                            style={{ 
                                                alignSelf: isYou ? 'flex-end' : 'flex-start', 
                                                maxWidth: '82%',
                                                display: 'flex',
                                                flexDirection: 'column',
                                                gap: '0.25rem'
                                            }}
                                        >
                                            <div style={{ display: 'flex', alignItems: 'center', gap: '0.45rem', alignSelf: isYou ? 'flex-end' : 'flex-start' }}>
                                                <span style={{ 
                                                    fontSize: '0.74rem', 
                                                    fontWeight: 700, 
                                                    color: isSystem ? '#a855f7' : (isAgent ? '#10b981' : (isYou ? 'var(--primary-color)' : '#64748b'))
                                                }}>
                                                    {msg.sender}
                                                </span>
                                                {msg.badge && (
                                                    <span style={{ 
                                                        fontSize: '0.65rem', 
                                                        padding: '0.1rem 0.4rem', 
                                                        borderRadius: '3px', 
                                                        background: isSystem ? 'rgba(168, 85, 247, 0.15)' : (isAgent ? 'rgba(16, 185, 129, 0.15)' : 'rgba(99, 102, 241, 0.15)'),
                                                        color: isSystem ? '#a855f7' : (isAgent ? '#10b981' : 'var(--primary-color)'),
                                                        fontWeight: 700
                                                    }}>
                                                        {msg.badge}
                                                    </span>
                                                )}
                                                <span style={{ fontSize: '0.7rem', color: 'var(--text-muted)' }}>{msg.time}</span>
                                            </div>

                                            <div style={{ 
                                                background: isSystem 
                                                    ? (isLight ? 'rgba(245, 243, 255, 0.95)' : 'rgba(168, 85, 247, 0.1)') 
                                                    : (isAgent 
                                                        ? (isLight ? 'rgba(236, 253, 245, 0.95)' : 'rgba(16, 185, 129, 0.1)') 
                                                        : (isYou 
                                                            ? (isLight ? 'rgba(238, 242, 255, 0.95)' : 'rgba(99, 102, 241, 0.18)') 
                                                            : (isLight ? '#f8fafc' : 'rgba(255, 255, 255, 0.04)'))),
                                                border: isSystem 
                                                    ? '1px solid rgba(168, 85, 247, 0.3)' 
                                                    : (isAgent 
                                                        ? '1px solid rgba(16, 185, 129, 0.3)' 
                                                        : (isYou 
                                                            ? '1px solid rgba(99, 102, 241, 0.35)' 
                                                            : '1px solid var(--border-color)')),
                                                padding: '0.85rem 1.1rem', 
                                                borderRadius: isYou 
                                                    ? 'var(--radius-md) var(--radius-md) 0 var(--radius-md)' 
                                                    : 'var(--radius-md) var(--radius-md) var(--radius-md) 0',
                                                color: 'var(--text-main)',
                                                fontSize: '0.9rem',
                                                lineHeight: 1.5,
                                                boxShadow: isLight ? '0 2px 8px rgba(15, 23, 42, 0.04)' : 'none'
                                            }}>
                                                {msg.text}
                                            </div>
                                        </div>
                                    );
                                })}
                            </div>

                            {/* Chat Input */}
                            <div style={{ padding: '1rem 1.5rem', borderTop: '1px solid var(--border-color)', background: isLight ? '#f8fafc' : 'var(--bg-card)' }}>
                                <div style={{ position: 'relative' }}>
                                    <input 
                                        type="text" 
                                        placeholder={`Reply as ${isAdmin ? 'System Administrator' : roleDisplay}...`} 
                                        value={input} 
                                        onChange={e => setInput(e.target.value)} 
                                        onKeyDown={(e) => { if (e.key === 'Enter') handleSendMessage(); }} 
                                        style={{ 
                                            width: '100%', 
                                            padding: '0.85rem 3.5rem 0.85rem 1.15rem', 
                                            background: isLight ? '#ffffff' : 'var(--bg-dark)', 
                                            border: isLight ? '1px solid rgba(203, 213, 225, 0.9)' : '1px solid var(--border-color)', 
                                            borderRadius: 'var(--radius-full)', 
                                            color: 'var(--text-main)', 
                                            fontSize: '0.9rem' 
                                        }} 
                                    />
                                    <button 
                                        onClick={handleSendMessage} 
                                        style={{ 
                                            position: 'absolute', 
                                            right: '0.4rem', 
                                            top: '50%', 
                                            transform: 'translateY(-50%)', 
                                            background: 'var(--primary-color)', 
                                            color: 'white', 
                                            border: 'none', 
                                            width: '32px', 
                                            height: '32px', 
                                            borderRadius: '50%', 
                                            display: 'flex', 
                                            alignItems: 'center', 
                                            justifyContent: 'center', 
                                            cursor: 'pointer' 
                                        }} 
                                        className="hover-lift"
                                    >
                                        <Send size={14} />
                                    </button>
                                </div>
                            </div>
                        </>
                    ) : (
                        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', color: 'var(--text-muted)', gap: '0.75rem' }}>
                            <Inbox size={44} style={{ opacity: 0.4 }} />
                            <h3 style={{ margin: 0, fontSize: '1.1rem', color: 'var(--text-main)' }}>No Coordination Channel Selected</h3>
                            <p style={{ margin: 0, fontSize: '0.88rem' }}>Choose an active channel from the list on the left to inspect or coordinate.</p>
                        </div>
                    )}
                </div>
            </div>

            {/* New Channel Modal */}
            {showNewModal && (
                <div style={{
                    position: 'fixed',
                    inset: 0,
                    background: 'rgba(0, 0, 0, 0.7)',
                    backdropFilter: 'blur(5px)',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    zIndex: 1000,
                    padding: '1rem'
                }}>
                    <div style={{
                        background: isLight ? '#ffffff' : '#0f172a',
                        border: '1px solid var(--border-color)',
                        borderRadius: 'var(--radius-lg)',
                        padding: '1.75rem',
                        width: '100%',
                        maxWidth: '520px',
                        boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.5)',
                        display: 'flex',
                        flexDirection: 'column',
                        gap: '1.2rem'
                    }}>
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                            <h2 style={{ margin: 0, fontSize: '1.3rem', fontWeight: 800 }}>Create Coordination Channel</h2>
                            <button 
                                onClick={() => setShowNewModal(false)}
                                style={{ background: 'none', border: 'none', color: 'var(--text-muted)', fontSize: '1.2rem', cursor: 'pointer' }}
                            >
                                ✕
                            </button>
                        </div>

                        <form onSubmit={handleCreateThread} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                            <div>
                                <label style={{ fontSize: '0.82rem', fontWeight: 700, display: 'block', marginBottom: '0.35rem' }}>Channel Subject / Task</label>
                                <input 
                                    type="text" 
                                    required 
                                    placeholder="e.g. Q4 Executive Sales Clearance" 
                                    value={newTitle}
                                    onChange={e => setNewTitle(e.target.value)}
                                    style={{ width: '100%', padding: '0.65rem', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-color)', background: isLight ? '#f8fafc' : 'rgba(255,255,255,0.05)', color: 'var(--text-main)' }}
                                />
                            </div>

                            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                                <div>
                                    <label style={{ fontSize: '0.82rem', fontWeight: 700, display: 'block', marginBottom: '0.35rem' }}>Target Department</label>
                                    <select 
                                        value={newDept} 
                                        onChange={e => setNewDept(e.target.value)}
                                        style={{ width: '100%', padding: '0.65rem', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-color)', background: isLight ? '#f8fafc' : '#0f172a', color: 'var(--text-main)' }}
                                    >
                                        <option value="hr">HR & People</option>
                                        <option value="sales">Sales & Commercial</option>
                                        <option value="support">Customer Support & IT</option>
                                        <option value="admin">System Administration</option>
                                    </select>
                                </div>
                                <div>
                                    <label style={{ fontSize: '0.82rem', fontWeight: 700, display: 'block', marginBottom: '0.35rem' }}>Priority Level</label>
                                    <select 
                                        value={newPriority} 
                                        onChange={e => setNewPriority(e.target.value)}
                                        style={{ width: '100%', padding: '0.65rem', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-color)', background: isLight ? '#f8fafc' : '#0f172a', color: 'var(--text-main)' }}
                                    >
                                        <option value="Normal">Normal</option>
                                        <option value="Medium">Medium</option>
                                        <option value="High">High</option>
                                        <option value="Critical">Critical</option>
                                    </select>
                                </div>
                            </div>

                            <div>
                                <label style={{ fontSize: '0.82rem', fontWeight: 700, display: 'block', marginBottom: '0.35rem' }}>Initial Request / Coordination Details</label>
                                <textarea 
                                    rows={4} 
                                    required 
                                    placeholder="Explain the cross-departmental coordination objective..."
                                    value={newPreview}
                                    onChange={e => setNewPreview(e.target.value)}
                                    style={{ width: '100%', padding: '0.65rem', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-color)', background: isLight ? '#f8fafc' : 'rgba(255,255,255,0.05)', color: 'var(--text-main)', resize: 'vertical' }}
                                />
                            </div>

                            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.75rem', marginTop: '0.5rem' }}>
                                <button 
                                    type="button" 
                                    onClick={() => setShowNewModal(false)}
                                    style={{ padding: '0.65rem 1.15rem', borderRadius: 'var(--radius-md)', border: '1px solid var(--border-color)', background: 'transparent', color: 'var(--text-muted)', cursor: 'pointer', fontWeight: 600 }}
                                >
                                    Cancel
                                </button>
                                <button 
                                    type="submit" 
                                    style={{ padding: '0.65rem 1.35rem', borderRadius: 'var(--radius-md)', border: 'none', background: 'var(--primary-color)', color: '#fff', cursor: 'pointer', fontWeight: 700 }}
                                    className="hover-lift"
                                >
                                    Launch Channel
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </div>
    );
}
