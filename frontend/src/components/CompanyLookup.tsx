"use client";

import { useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import styles from "@/styles/Dashboard.module.css";

export default function CompanyLookup({ companies }: { companies: string[] }) {
  const [query, setQuery] = useState("");
  const router = useRouter();

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return companies.slice(0, 30);
    return companies.filter((name) => name.toLowerCase().includes(q)).slice(0, 30);
  }, [companies, query]);

  return (
    <section>
      <h2>Company Detail</h2>
      <div className={styles.card}>
        <h3>Search Company</h3>
        <input
          className={styles.input}
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Type company name, e.g. Company_00001"
        />
        <div className={styles.listBox}>
          {filtered.map((name) => (
            <button key={name} className={styles.listItem} onClick={() => router.push(`/company/${name}`)}>
              {name}
            </button>
          ))}
        </div>
      </div>
    </section>
  );
}
