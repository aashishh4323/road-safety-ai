interface Props {
  severity: string;
}

export function SeverityBadge({ severity }: Props) {
  const normalized = severity.toLowerCase();
  const className = `badge severity-${normalized}`;
  return <span className={className}>{severity}</span>;
}
