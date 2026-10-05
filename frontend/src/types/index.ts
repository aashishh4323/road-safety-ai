export type Severity = 'info' | 'low' | 'medium' | 'high' | 'critical';

export interface EventItem {
  id: string;
  event_type: string;
  timestamp: string;
  source_id: string;
  severity: Severity | string;
  status: string;
  description: string;
}

export interface AlertItem {
  id: string;
  event_id: string;
  severity: Severity | string;
  title: string;
  message: string;
  timestamp: string;
  source: string;
  status: string;
}

export interface DashboardSummary {
  total_events: number;
  active_alerts: number;
  critical_incidents: number;
  potholes_detected: number;
  helmet_violations: number;
  seatbelt_violations: number;
  vehicles_detected: number;
}
