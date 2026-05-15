import styles from "@/styles/Dashboard.module.css";
import MonthlyChart from "@/components/MonthlyChart";
import { getExecutive } from "@/lib/api";

export default async function HomePage() {
  const data = await getExecutive();
  return (
    <section>
      <h2>Executive Overview</h2>
      <div className={styles.cardGrid}>
        <div className={styles.card}><h4>Total Companies</h4><p>{data.total_companies}</p></div>
        <div className={styles.card}><h4>Average Partnership Score</h4><p>{data.avg_partnership_score}</p></div>
        <div className={styles.card}><h4>Projected Sponsorship Revenue</h4><p>Rs. {Math.round(data.projected_sponsorship_revenue).toLocaleString()}</p></div>
        <div className={styles.card}><h4>Top Outreach Month</h4><p>{data.top_outreach_month}</p></div>
      </div>
      <div className={styles.card}>
        <h3>Monthly Outreach Success Trends</h3>
        <MonthlyChart data={data.monthly_outreach_success} />
      </div>
    </section>
  );
}
