import styles from "@/styles/Dashboard.module.css";
import { getRecommendations } from "@/lib/api";

export default async function TargetsPage() {
  const data = await getRecommendations();
  return (
    <section>
      <h2>Target Ranking Dashboard</h2>
      <table className={styles.table}><thead><tr><th>Company</th><th>Partnership Score</th><th>Expected Value</th><th>Conversion Probability</th><th>Outreach Timing</th><th>Reasoning</th></tr></thead><tbody>
      {data.items.map((row: any) => (<tr key={row.company_name}><td>{row.company_name}</td><td>{row.partnership_score}</td><td>Rs. {Math.round(row.expected_sponsorship_value).toLocaleString()}</td><td>{row.conversion_probability}%</td><td>{row.best_contact_window}</td><td>{row.reasoning}</td></tr>))}
      </tbody></table>
    </section>
  );
}
