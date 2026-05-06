export const getAnomalies = async () => {
  const res = await fetch("http://localhost:8000/anomalies");
  return res.json();
};