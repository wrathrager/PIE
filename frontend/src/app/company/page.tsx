import CompanyLookup from "@/components/CompanyLookup";
import { getCompanies } from "@/lib/api";

export default async function CompanyPage() {
  const data = await getCompanies();
  return <CompanyLookup companies={data.items || []} />;
}
