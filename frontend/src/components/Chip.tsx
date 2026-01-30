import React from "react";


type Props = {
  text: string;
};


export default function Chip({ text }: Props) {
  return (
    <span
      style={{
        display: "inline-block",
        padding: "4px 8px",
        margin: "0 6px 6px 0",
        borderRadius: 999,
        background: "#f1f1f1",
        fontSize: 12
      }}
    >
      {text}
    </span>
  );
}
