import React from "react";
import { Routes, Route, Link } from "react-router-dom";
import AnalyzePage from "./pages/AnalyzePage";
import HistoryPage from "./pages/HistoryPage";
import ResultPage from "./pages/ResultPage";


const shellStyle: React.CSSProperties = {
  fontFamily: "system-ui, Arial, sans-serif",
  maxWidth: 980,
  margin: "0 auto",
  padding: 16
};


const navStyle: React.CSSProperties = {
  display: "flex",
  gap: 12,
  alignItems: "center",
  marginBottom: 16
};


export default function App() {
  return (
    <div style={shellStyle}>
      <div style={navStyle}>
        <div style={{ fontWeight: 700 }}>AI Resume Analyzer</div>
        <Link to="/">Analyze</Link>
        <Link to="/history">History</Link>
      </div>


      <Routes>
        <Route path="/" element={<AnalyzePage />} />
        <Route path="/history" element={<HistoryPage />} />
        <Route path="/result/:id" element={<ResultPage />} />
      </Routes>
    </div>
  );
}
