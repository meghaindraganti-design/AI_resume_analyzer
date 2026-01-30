export type AnalyzeResponse = {
  id: number;
  overall_score: number;
  skill_score: number;
  experience_score: number;
  education_score: number;
  semantic_score: number;
  matched_skills: string[];
  missing_skills: string[];
  summary: string;
  created_at: string;
};


export type AnalysisDetail = AnalyzeResponse & {
  resume_filename: string;
  resume_text: string;
  job_text: string;
};


const API_BASE = "http://127.0.0.1:8000/api";


export async function analyzeResume(file: File, jobDescription: string): Promise<AnalyzeResponse> {
  const fd = new FormData();
  fd.append("resume_file", file);
  fd.append("job_description", jobDescription);


  const res = await fetch(`${API_BASE}/resume/analyze`, {
    method: "POST",
    body: fd
  });


  if (!res.ok) {
    const msg = await res.text();
    throw new Error(msg || "Analyze failed");
  }
  return res.json();
}


export async function listAnalysis(limit = 25): Promise<AnalyzeResponse[]> {
  const res = await fetch(`${API_BASE}/analysis?limit=${limit}`);
  if (!res.ok) throw new Error("Failed to load history");
  return res.json();
}


export async function getAnalysis(id: number): Promise<AnalysisDetail> {
  const res = await fetch(`${API_BASE}/analysis/${id}`);
  if (!res.ok) throw new Error("Failed to load analysis");
  return res.json();
}
