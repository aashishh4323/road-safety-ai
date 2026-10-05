interface Props {
  title: string;
  value: number;
}

export function StatCard({ title, value }: Props) {
  return (
    <div className="card stat-card">
      <h3>{title}</h3>
      <p>{value}</p>
    </div>
  );
}
