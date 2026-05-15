import HeatmapScatter from "@/components/HeatmapScatter";
import styles from "@/styles/Dashboard.module.css";
import { getHeatmaps } from "@/lib/api";

export default async function HeatmapsPage() {
  const data = await getHeatmaps();
  return (
    <section>
      <h2>Outreach Heatmaps</h2>
      <div className={styles.card}><h3>Month vs Conversion Probability</h3><HeatmapScatter data={data.month_vs_conversion} /></div>
      <div className={styles.card}><h3>Industry vs Sponsorship Value</h3><HeatmapScatter data={data.industry_vs_value} /></div>
    </section>
  );
}
