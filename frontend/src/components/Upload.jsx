import React, { useState } from "react";
import { uploadFile } from "../services/api";

export default function Upload({ setData }) {
  const [file, setFile] = useState(null);

  const handleUpload = async () => {
    const res = await uploadFile(file);
    setData(res.anomalies);
  };

  return (
    <div>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Upload</button>
    </div>
  );
}