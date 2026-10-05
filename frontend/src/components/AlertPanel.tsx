import { api } from '../services/api';
import type { AlertItem } from '../types';
import { SeverityBadge } from './SeverityBadge';

interface Props {
  alerts: AlertItem[];
  onUpdated: () => void;
}

export function AlertPanel({ alerts, onUpdated }: Props) {
  return (
    <div className="card">
      <h2>Active Alerts</h2>
      {alerts.length === 0 && <p>No active alerts.</p>}
      {alerts.map((alert) => (
        <div key={alert.id} className="alert-item">
          <div>
            <strong>{alert.title}</strong>
            <p>{alert.message}</p>
            <small>{new Date(alert.timestamp).toLocaleString()} | {alert.source}</small>
          </div>
          <div>
            <SeverityBadge severity={alert.severity} />
            <div className="alert-actions">
              <button onClick={() => api.acknowledgeAlert(alert.id).then(onUpdated)}>Acknowledge</button>
              <button onClick={() => api.resolveAlert(alert.id).then(onUpdated)}>Resolve</button>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}
