import { createContext, useContext, useState } from 'react';

const CoordinationContext = createContext();

export function CoordinationProvider({ children }) {
    const [threads, setThreads] = useState([
        { 
            id: 1, 
            title: 'Q4 Parental Leave Handover & Policy Ingestion', 
            dept: 'hr', 
            status: 'Active', 
            priority: 'High',
            time: '10:42 AM', 
            preview: 'Employee requesting clarification on parental leave duration and team project handover protocol.',
            agent: 'HR Sentinel Worker',
            coordinator: 'Supervisor (LangGraph)',
            messages: [
                { id: 101, sender: 'Employee (Jane Smith)', text: 'Hello, I need to understand our corporate parental leave duration and how the automatic handover protocol works.', time: '10:40 AM', isYou: false, badge: 'Employee' },
                { id: 102, sender: 'Supervisor Agent (LangGraph)', text: 'Intent classified as: HR_POLICY_INQUIRY. Routing state context to HR Sentinel Worker with user credentials.', time: '10:41 AM', isSystem: true, badge: 'Supervisor' },
                { id: 103, sender: 'HR Sentinel Worker', text: 'According to our updated hr_policy.md in Qdrant vector store, employees are entitled to 12 weeks of paid parental leave. A formal handover plan must be filed 14 days in advance.', time: '10:42 AM', isAgent: true, badge: 'HR Agent' }
            ]
        },
        { 
            id: 2, 
            title: 'Commercial AI Suite ($2,400) Order Review', 
            dept: 'sales', 
            status: 'Under Review', 
            priority: 'Urgent',
            time: '11:15 AM', 
            preview: 'High-value transaction for 2x Enterprise AI Suite exceeds $1,000 threshold and triggered HITL review.',
            agent: 'Sales Copilot Worker',
            coordinator: 'Supervisor (LangGraph)',
            messages: [
                { id: 201, sender: 'Sales Director (Marcus Vance)', text: 'Client Acme Corp is purchasing 2x Enterprise AI Suites ($2,400.00 total amount).', time: '11:10 AM', isYou: false, badge: 'Sales Director' },
                { id: 202, sender: 'Supervisor Agent (LangGraph)', text: 'Evaluating commercial rules: Total amount $2,400.00 > $1,000.00. Automatic transaction halted.', time: '11:12 AM', isSystem: true, badge: 'Supervisor' },
                { id: 203, sender: 'HITL Security Gate', text: 'Approval request #6 created with status PENDING. Awaiting managerial digital authorization.', time: '11:15 AM', isAgent: true, badge: 'Safety Gate' }
            ]
        },
        { 
            id: 3, 
            title: 'Production PostgreSQL Failover & Vector Sync', 
            dept: 'support', 
            status: 'Active', 
            priority: 'Critical',
            time: '09:30 AM', 
            preview: 'Dual-database health monitor auto-switched to enterprise.db SQLite during network partition test.',
            agent: 'Support Sentinel Worker',
            coordinator: 'Supervisor (LangGraph)',
            messages: [
                { id: 301, sender: 'System Monitor', text: 'Notice: PostgreSQL connection timed out (Simulated partition). Triggering automated resilience fallback.', time: '09:28 AM', isSystem: true, badge: 'Monitor' },
                { id: 302, sender: 'Support Sentinel Worker', text: 'Failover successful: Connected to local SQLite store at enterprise.db. Zero downtime experienced.', time: '09:30 AM', isAgent: true, badge: 'Support Agent' }
            ]
        },
        { 
            id: 4, 
            title: 'Cross-Department RBAC Governance & Audit Review', 
            dept: 'admin', 
            status: 'Active', 
            priority: 'Normal',
            time: 'Yesterday', 
            preview: 'Centralized compliance audit log verification across Executive, HR, Sales, and Support roles.',
            agent: 'Platform Governance Engine',
            coordinator: 'Supervisor (LangGraph)',
            messages: [
                { id: 401, sender: 'System Administrator', text: 'Executing scheduled forensic audit verification on /api/admin/audit-logs across 5 active roles.', time: 'Yesterday 04:30 PM', isYou: true, badge: 'Admin' },
                { id: 402, sender: 'Platform Governance Engine', text: 'Audit verification complete: 100% cryptographic integrity confirmed. No unauthorized permission escalation detected.', time: 'Yesterday 04:31 PM', isAgent: true, badge: 'Governance' }
            ]
        },
        { 
            id: 5, 
            title: 'New Workstation & VPN Credential Provisioning', 
            dept: 'support', 
            status: 'Resolved', 
            priority: 'Medium',
            time: '2 days ago', 
            preview: 'IT Support SOP ticket #14 resolved: Secure VPN profile and developer credentials issued.',
            agent: 'Support Sentinel Worker',
            coordinator: 'Supervisor (LangGraph)',
            messages: [
                { id: 501, sender: 'Employee (Sarah Connor)', text: 'Need secure VPN access profile for remote developer environment.', time: '2 days ago', isYou: false, badge: 'Employee' },
                { id: 502, sender: 'Support Sentinel Worker', text: 'Verified employee profile in database. Issued WireGuard profile according to support_sop.md. Ticket closed.', time: '2 days ago', isAgent: true, badge: 'Support Agent' }
            ]
        }
    ]);

    const addThread = (dept, title, preview, priority = 'Normal') => {
        const newThread = {
            id: Date.now(),
            title,
            dept: dept.toLowerCase(),
            status: 'Active',
            priority,
            time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
            preview,
            agent: `${dept.toUpperCase()} Agent Worker`,
            coordinator: 'Supervisor (LangGraph)',
            messages: [
                {
                    id: Date.now() + 1,
                    sender: 'You',
                    text: preview,
                    time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
                    isYou: true,
                    badge: 'Requester'
                },
                {
                    id: Date.now() + 2,
                    sender: 'Supervisor Agent (LangGraph)',
                    text: `New coordination channel initiated for ${dept.toUpperCase()} department. Routing state to worker agent.`,
                    time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
                    isSystem: true,
                    badge: 'Supervisor'
                }
            ]
        };
        setThreads(prev => [newThread, ...prev]);
        return newThread;
    };

    const addMessageToThread = (threadId, text, sender = 'You', isYou = true, badge = 'Admin') => {
        const timeStr = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        const newMsg = {
            id: Date.now(),
            sender,
            text,
            time: timeStr,
            isYou,
            badge
        };

        setThreads(prev => prev.map(t => {
            if (t.id === threadId) {
                return {
                    ...t,
                    preview: text,
                    time: timeStr,
                    messages: [...(t.messages || []), newMsg]
                };
            }
            return t;
        }));
    };

    const updateThreadStatus = (threadId, newStatus) => {
        setThreads(prev => prev.map(t => {
            if (t.id === threadId) {
                return { ...t, status: newStatus };
            }
            return t;
        }));
    };

    return (
        <CoordinationContext.Provider value={{ 
            threads, 
            addThread, 
            setThreads, 
            addMessageToThread, 
            updateThreadStatus 
        }}>
            {children}
        </CoordinationContext.Provider>
    );
}

export function useCoordination() {
    return useContext(CoordinationContext);
}
