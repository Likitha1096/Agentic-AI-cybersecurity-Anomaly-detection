import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from "recharts";

export default function AnomalyChart({ data = [] }) {
  return (
    <div style={{ marginTop: "30px" }}>
      <h3>User Activity (Count)</h3>
      <BarChart width={600} height={300} data={data}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="user" />
        <YAxis />
        <Tooltip />
        <Bar dataKey="count" />
      </BarChart>
    </div>
  );
}

export function RiskChart({ data = [] }) {
  return (
    <div style={{ marginTop: "30px" }}>
      <h3>Risk Scores</h3>
      <BarChart width={600} height={300} data={data}>
        <CartesianGrid strokeDasharray="3 3" />
        <XAxis dataKey="user" />
        <YAxis />
        <Tooltip />
        <Bar dataKey="risk_score" />
      </BarChart>
    </div>
  );
}