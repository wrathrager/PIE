import styles from "@/styles/Dashboard.module.css";
import { getCompany } from "@/lib/api";

export default async function CompanyDetailPage({ params }: { params: { name: string } }) {
  const data = await getCompany(params.name);
  return (
    <section>
      <h2>Company Detail: {params.name}</h2>
      <div className={styles.cardGrid}>
        <div className={styles.card}><h4>Industry</h4><p>{data.industry}</p></div>
        <div className={styles.card}><h4>Partnership Score</h4><p>{data.partnership_score}</p></div>
        <div className={styles.card}><h4>Conversion Probability</h4><p>{data.conversion_probability}%</p></div>
        <div className={styles.card}><h4>Expected Value</h4><p>Rs. {Math.round(data.expected_sponsorship_value || 0).toLocaleString()}</p></div>
      </div>
      <div className={styles.card}>
        <h3>AI Recommendation</h3>
        <p>Best contact window: {data.best_contact_window}</p>
      </div>
    </section>
  );
}
