import type { EventItem } from '../types';
import { SeverityBadge } from './SeverityBadge';

interface Props {
  events: EventItem[];
}

export function EventTable({ events }: Props) {
  return (
    <div className="card">
      <h2>Recent Events</h2>
      <table>
        <thead>
          <tr>
            <th>Timestamp</th>
            <th>Type</th>
            <th>Severity</th>
            <th>Source</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {events.map((event) => (
            <tr key={event.id}>
              <td>{new Date(event.timestamp).toLocaleString()}</td>
              <td>{event.event_type}</td>
              <td><SeverityBadge severity={event.severity} /></td>
              <td>{event.source_id}</td>
              <td>{event.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
