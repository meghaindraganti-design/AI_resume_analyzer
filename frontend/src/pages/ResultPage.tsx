import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

import { AnalysisDetail, getAnalysis } from "../lib/api";
import Chip from "../components/Chip";
import ScoreBars from "../components/ScoreBars";
import ScoreChart from "../components/ScoreChart";


const card: React.CSSProperties = {
  border: "1px solid #ddd",
  borderRadius: 12,
  padding: 16
};


export default function ResultPage() {
  const { id } = useParams();
  const [data, setData] = useState<AnalysisDetail | null>(null);
  const [err, setErr] = useState("");


  useEffect(() => {
    (async () => {
      setErr("");
      try {
        const res = await getAnalysis(Number(id));
        setData(res);
      } catch (e: any) {
        setErr(e?.message || "Failed");
      }
    })();
  }, [id]);


  if (err) return <div style={{ color: "crimson" }}>{err}</div>;
  if (!data) return <div>Loading...</div>;


  return (
    <div style={card}>
      <div style={{ display: "flex", justifyContent: "space-between", gap: 12, flexWrap: "wrap" }}>
        <div>
          <div style={{ fontWeight: 700, marginBottom: 6 }}>Overall score</div>
          <div style={{ fontSize: 34, fontWeight: 800 }}>{Math.round(data.overall_score)}/100</div>
          <div style={{ marginTop: 6, color: "#333" }}>{data.summary}</div>
        </div>


        <div style={{ width: 340, maxWidth: "100%" }}>
          <ScoreChart
            skill={data.skill_score}
            experience={data.experience_score}
            education={data.education_score}
            semantic={data.semantic_score}
          />
        </div>
      </div>


      <div style={{ marginTop: 16 }}>
        <ScoreBars label="Skills" value={data.skill_score} />
        <ScoreBars label="Experience" value={data.experience_score} />
        <ScoreBars label="Education" value={data.education_score} />
        <ScoreBars label="Semantic" value={data.semantic_score} />
      </div>


      <div style={{ marginTop: 16 }}>
        <div style={{ fontWeight: 700, marginBottom: 8 }}>Matched skills</div>
        <div>
          {data.matched_skills.length ? data.matched_skills.map((s) => <Chip key={s} text={s} />) : "None detected"}
        </div>
      </div>


      <div style={{ marginTop: 16 }}>
        <div style={{ fontWeight: 700, marginBottom: 8 }}>Missing skills</div>
        <div>
          {data.missing_skills.length ? data.missing_skills.map((s) => <Chip key={s} text={s} />) : "None detected"}
        </div>
      </div>


      <div style={{ marginTop: 16 }}>
        <div style={{ fontWeight: 700, marginBottom: 8 }}>Inputs</div>


        <div style={{ marginBottom: 10 }}>
          <div style={{ fontWeight: 600 }}>Resume file</div>
          <div style={{ color: "#444" }}>{data.resume_filename}</div>
        </div>


        <details>
          <summary style={{ cursor: "pointer" }}>Show resume text</summary>
          <pre style={{ whiteSpace: "pre-wrap", marginTop: 10 }}>{data.resume_text}</pre>
        </details>


        <details style={{ marginTop: 10 }}>
          <summary style={{ cursor: "pointer" }}>Show job description</summary>
          <pre style={{ whiteSpace: "pre-wrap", marginTop: 10 }}>{data.job_text}</pre>
        </details>
      </div>
    </div>
  );
}
