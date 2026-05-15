"use client";

import { CartesianGrid, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis } from "recharts";

export default function HeatmapScatter({ data }: { data: { x: string; y: string; value: number }[] }) {
  const normalized = data.map((d) => ({
    x: Number(d.x.replace("Q", "")) || Number(d.x),
    y: d.y.length,
    value: d.value,
    label: `${d.y}-${d.x}`,
  }));

  return (
    <ResponsiveContainer width="100%" height={360}>
      <ScatterChart>
        <CartesianGrid />
        <XAxis dataKey="x" name="X" />
        <YAxis dataKey="y" name="Y" />
        <Tooltip cursor={{ strokeDasharray: "3 3" }} formatter={(v) => Number(v).toFixed(2)} labelFormatter={(_, payload) => payload?.[0]?.payload?.label || ""} />
        <Scatter data={normalized} fill="#e76f51" />
      </ScatterChart>
    </ResponsiveContainer>
  );
}
