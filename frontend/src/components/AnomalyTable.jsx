export default function AnomalyTable({ data = [] }) {
  return (
    <table border="1" style={{ width: "100%", marginTop: "20px" }}>
      <thead>
        <tr>
          <th>User</th>
          <th>Count</th>
          <th>Unique Computers</th>
          <th>Risk Score</th>
          <th>Reason</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        {data.map((row, i) => {
          const isHighRisk = row.risk_score > 0.8;

          return (
            <tr
              key={i}
              style={{
                backgroundColor: isHighRisk ? "#ffcccc" : "white",
                color: isHighRisk ? "#990000" : "black",
                fontWeight: isHighRisk ? "bold" : "normal"
              }}
            >
              <td>{row.user}</td>
              <td>{row.count}</td>
              <td>{row.unique_computers}</td>
              <td>{row.risk_score}</td>
              <td>{row.reason}</td>
              <td>{row.action}</td>
            </tr>
          );
        })}
      </tbody>
    </table>
  );
}