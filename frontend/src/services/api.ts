import type { AlertItem, DashboardSummary, EventItem } from '../types';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000';

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  });
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }
  return (await response.json()) as T;
}

export const api = {
  getSummary: () => request<DashboardSummary>('/api/dashboard/summary'),
  getRecentEvents: () => request<{ items: EventItem[] }>('/api/dashboard/recent-events'),
  getActiveAlerts: () => request<{ items: AlertItem[] }>('/api/dashboard/active-alerts'),
  acknowledgeAlert: (id: string) => request<AlertItem>(`/api/alerts/${id}/acknowledge`, { method: 'POST' }),
  resolveAlert: (id: string) => request<AlertItem>(`/api/alerts/${id}/resolve`, { method: 'POST' }),
};
