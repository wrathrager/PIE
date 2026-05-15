import "./globals.css";
import styles from "@/styles/Layout.module.css";
import Link from "next/link";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className={styles.shell}>
          <aside className={styles.sidebar}>
            <h1>PIE</h1>
            <nav>
              <Link href="/">Executive Overview</Link>
              <Link href="/targets">Target Ranking</Link>
              <Link href="/heatmaps">Outreach Heatmaps</Link>
              <Link href="/company">Company Detail</Link>
              <Link href="/volunteers">Volunteers</Link>
            </nav>
          </aside>
          <main className={styles.main}>{children}</main>
        </div>
      </body>
    </html>
  );
}
