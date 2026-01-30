import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { AnalyzeResponse, listAnalysis } from "../lib/api";


const card: React.CSSProperties = {
  border: "1px solid #ddd",
  borderRadius: 12,
  padding: 16
};


export default function HistoryPage() {
  const [items, setItems] = useState<AnalyzeResponse[]>([]);
  const [err, setErr] = useState("");


  useEffect(() => {
    (async () => {
      try {
        const res = await listAnalysis(25);
        setItems(res);
      } catch (e: any) {
        setErr(e?.message || "Failed");
      }
    })();
  }, []);


  return (
    <div style={card}>
      <div style={{ fontWeight: 700, marginBottom: 10 }}>History</div>
      {err ? <div style={{ color: "crimson" }}>{err}</div> : null}


      <div style={{ display: "grid", gap: 10 }}>
        {items.map((x) => (
          <div key={x.id} style={{ border: "1px solid #eee", borderRadius: 10, padding: 12 }}>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <Link to={`/result/${x.id}`}>Analysis #{x.id}</Link>
              <div>{Math.round(x.overall_score)}/100</div>
            </div>
            <div style={{ marginTop: 6, color: "#333" }}>{x.summary}</div>
            <div style={{ marginTop: 6, fontSize: 12, color: "#666" }}>
              {new Date(x.created_at).toLocaleString()}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
