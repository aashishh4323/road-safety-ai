import { AlertPanel } from '../components/AlertPanel';
import { DashboardChart } from '../components/DashboardChart';
import { EventDetails } from '../components/EventDetails';
import { EventTable } from '../components/EventTable';
import { FilterPanel } from '../components/FilterPanel';
import { Navbar } from '../components/Navbar';
import { Sidebar } from '../components/Sidebar';
import { StatCard } from '../components/StatCard';
import { useDashboard } from '../hooks/useDashboard';

export function DashboardPage() {
  const { summary, events, alerts, loading, reload } = useDashboard();

  return (
    <div className="layout">
      <Navbar />
      <div className="content">
        <Sidebar />
        <main>
          {loading && <p>Loading dashboard...</p>}
          <section className="stats-grid">
            <StatCard title="Total Events" value={summary.total_events} />
            <StatCard title="Active Alerts" value={summary.active_alerts} />
            <StatCard title="Critical Incidents" value={summary.critical_incidents} />
            <StatCard title="Potholes" value={summary.potholes_detected} />
            <StatCard title="Helmet Violations" value={summary.helmet_violations} />
            <StatCard title="Seatbelt Violations" value={summary.seatbelt_violations} />
            <StatCard title="Vehicles Detected" value={summary.vehicles_detected} />
          </section>
          <EventTable events={events} />
          <AlertPanel alerts={alerts} onUpdated={reload} />
          <FilterPanel />
          <EventDetails />
          <DashboardChart />
        </main>
      </div>
    </div>
  );
}
