import React from "react";
import { Radar } from "react-chartjs-2";
import {
  Chart as ChartJS,
  RadialLinearScale,
  PointElement,
  LineElement,
  Filler,
  Tooltip,
  Legend
} from "chart.js";


ChartJS.register(RadialLinearScale, PointElement, LineElement, Filler, Tooltip, Legend);


type Props = {
  skill: number;
  experience: number;
  education: number;
  semantic: number;
};


export default function ScoreChart({ skill, experience, education, semantic }: Props) {
  const data = {
    labels: ["Skills", "Experience", "Education", "Semantic"],
    datasets: [
      {
        label: "Score",
        data: [skill, experience, education, semantic],
        borderWidth: 2
      }
    ]
  };


  const options = {
    responsive: true,
    scales: {
      r: {
        suggestedMin: 0,
        suggestedMax: 100
      }
    }
  };


  return <Radar data={data} options={options} />;
}
