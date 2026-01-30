import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { analyzeResume } from "../lib/api";


const card: React.CSSProperties = {
  border: "1px solid #ddd",
  borderRadius: 12,
  padding: 16
};


export default function AnalyzePage() {
  const nav = useNavigate();
  const [file, setFile] = useState<File | null>(null);
  const [job, setJob] = useState<string>("");
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState<string>("");


  async function onAnalyze() {
    setErr("");
    if (!file) {
      setErr("Select a resume file.");
      return;
    }
    if (job.trim().length < 10) {
      setErr("Paste a job description.");
      return;
    }


    setLoading(true);
    try {
      const res = await analyzeResume(file, job);
      nav(`/result/${res.id}`);
    } catch (e: any) {
      setErr(e?.message || "Failed");
    } finally {
      setLoading(false);
    }
  }


  return (
    <div style={card}>
      <div style={{ fontWeight: 700, marginBottom: 10 }}>Analyze a resume</div>


      <div style={{ marginBottom: 12 }}>
        <div style={{ marginBottom: 6 }}>Resume file (PDF, DOCX, or TXT)</div>
        <input
          type="file"
          accept=".pdf,.docx,.txt"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
        />
      </div>


      <div style={{ marginBottom: 12 }}>
        <div style={{ marginBottom: 6 }}>Job description</div>
        <textarea
          value={job}
          onChange={(e) => setJob(e.target.value)}
          rows={10}
          style={{ width: "100%", padding: 10 }}
          placeholder="Paste job description here"
        />
      </div>


      {err ? <div style={{ color: "crimson", marginBottom: 10 }}>{err}</div> : null}


      <button
        onClick={onAnalyze}
        disabled={loading}
        style={{ padding: "10px 14px", cursor: loading ? "not-allowed" : "pointer" }}
      >
        {loading ? "Analyzing..." : "Analyze"}
      </button>
    </div>
  );
}
