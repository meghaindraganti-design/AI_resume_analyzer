import React from "react";


type Props = {
  label: string;
  value: number;
};


export default function ScoreBars({ label, value }: Props) {
  const outer: React.CSSProperties = {
    width: "100%",
    height: 10,
    background: "#eee",
    borderRadius: 8,
    overflow: "hidden"
  };


  const inner: React.CSSProperties = {
    width: `${Math.max(0, Math.min(100, value))}%`,
    height: "100%",
    background: "#111"
  };


  return (
    <div style={{ marginBottom: 10 }}>
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 4 }}>
        <div>{label}</div>
        <div>{Math.round(value)}</div>
      </div>
      <div style={outer}>
        <div style={inner} />
      </div>
    </div>
  );
}
