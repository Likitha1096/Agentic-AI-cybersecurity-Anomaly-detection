import { useEffect, useState } from "react";
import { getAnomalies } from "../services/api";
import AnomalyTable from "./AnomalyTable";
import AnomalyChart, { RiskChart } from "./AnomalyChart";

export default function Dashboard() {
  const [data, setData] = useState([]);

  useEffect(() => {
    getAnomalies().then(setData);
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h2>🔐 Cybersecurity Anomaly Dashboard</h2>

      <AnomalyChart data={data} />
      <RiskChart data={data} />

      <AnomalyTable data={data} />
    </div>
  );
}