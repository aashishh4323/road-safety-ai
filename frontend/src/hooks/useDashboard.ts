import { useEffect, useState } from 'react';

import { api } from '../services/api';
import type { AlertItem, DashboardSummary, EventItem } from '../types';

const fallbackSummary: DashboardSummary = {
  total_events: 0,
  active_alerts: 0,
  critical_incidents: 0,
  potholes_detected: 0,
  helmet_violations: 0,
  seatbelt_violations: 0,
  vehicles_detected: 0,
};

export function useDashboard() {
  const [summary, setSummary] = useState<DashboardSummary>(fallbackSummary);
  const [events, setEvents] = useState<EventItem[]>([]);
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [loading, setLoading] = useState(true);

  async function load() {
    setLoading(true);
    try {
      const [summaryResp, eventsResp, alertsResp] = await Promise.all([
        api.getSummary(),
        api.getRecentEvents(),
        api.getActiveAlerts(),
      ]);
      setSummary(summaryResp);
      setEvents(eventsResp.items);
      setAlerts(alertsResp.items);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load();
  }, []);

  return { summary, events, alerts, loading, reload: load };
}
