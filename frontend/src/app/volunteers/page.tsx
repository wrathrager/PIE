"use client";

import { FormEvent, useEffect, useState } from "react";
import styles from "@/styles/Dashboard.module.css";

const API = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api/v1";

type Volunteer = { id: number; name: string };
type AnalyticsRow = { volunteer_name: string; total_assigned: number; converted: number; conversion_rate: number };

type Analytics = { pending_outreach: number; all_stats: AnalyticsRow[] };

export default function VolunteersPage() {
  const [name, setName] = useState("");
  const [volunteerId, setVolunteerId] = useState("");
  const [companyName, setCompanyName] = useState("Company_00001");
  const [status, setStatus] = useState("Not Contacted");
  const [volunteers, setVolunteers] = useState<Volunteer[]>([]);
  const [analytics, setAnalytics] = useState<Analytics>({ pending_outreach: 0, all_stats: [] });

  const load = async () => {
    const [vRes, aRes] = await Promise.all([
      fetch(`${API}/volunteers`, { cache: "no-store" }),
      fetch(`${API}/volunteers/analytics`, { cache: "no-store" }),
    ]);
    const vData = await vRes.json();
    const aData = await aRes.json();
    setVolunteers(vData.items || []);
    setAnalytics(aData);
    if (!volunteerId && vData.items?.length) {
      setVolunteerId(String(vData.items[0].id));
    }
  };

  useEffect(() => {
    load();
  }, []);

  const onCreateVolunteer = async (e: FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    await fetch(`${API}/volunteers`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name: name.trim() }),
    });
    setName("");
    await load();
  };

  const onAssign = async (e: FormEvent) => {
    e.preventDefault();
    if (!volunteerId || !companyName.trim()) return;
    await fetch(`${API}/volunteers/assign`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        volunteer_id: Number(volunteerId),
        company_name: companyName.trim(),
        status,
        response_status: "Pending",
      }),
    });
    await load();
  };

  return (
    <section>
      <h2>Volunteer Management</h2>
      <div className={styles.formGrid}>
        <form className={styles.card} onSubmit={onCreateVolunteer}>
          <h3>Create Volunteer</h3>
          <input className={styles.input} placeholder="Volunteer name" value={name} onChange={(e) => setName(e.target.value)} />
          <button className={styles.button} type="submit">Add Volunteer</button>
        </form>

        <form className={styles.card} onSubmit={onAssign}>
          <h3>Assign Company</h3>
          <select className={styles.input} value={volunteerId} onChange={(e) => setVolunteerId(e.target.value)}>
            <option value="">Select volunteer</option>
            {volunteers.map((v) => (
              <option key={v.id} value={v.id}>{v.name}</option>
            ))}
          </select>
          <input className={styles.input} placeholder="Company_01234" value={companyName} onChange={(e) => setCompanyName(e.target.value)} />
          <select className={styles.input} value={status} onChange={(e) => setStatus(e.target.value)}>
            <option>Not Contacted</option>
            <option>Contacted</option>
            <option>In Progress</option>
            <option>Negotiation</option>
            <option>Converted</option>
          </select>
          <button className={styles.button} type="submit">Assign</button>
        </form>
      </div>

      <div className={styles.cardGrid}>
        <div className={styles.card}><h4>Pending Outreach</h4><p>{analytics.pending_outreach}</p></div>
      </div>

      <table className={styles.table}>
        <thead><tr><th>Volunteer</th><th>Assigned</th><th>Converted</th><th>Conversion Rate</th></tr></thead>
        <tbody>
          {analytics.all_stats.map((row) => (
            <tr key={row.volunteer_name}>
              <td>{row.volunteer_name}</td>
              <td>{row.total_assigned}</td>
              <td>{row.converted}</td>
              <td>{row.conversion_rate}%</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
