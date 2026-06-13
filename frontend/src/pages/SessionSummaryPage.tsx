import { useParams } from "react-router-dom";

export function SessionSummaryPage() {
  const { id } = useParams();

  return (
    <div className="min-h-screen p-8">
      <h1 className="text-2xl font-medium mb-4">Sieve · Session summary</h1>
      <p className="text-gray-600 mb-2">Session: {id}</p>
      <p className="text-gray-600">
        Screen 4. Shortlist table + dual export (shortlist / shortlist+maybe).
      </p>
      <p className="mt-4 text-sm text-gray-500">
        TODO: implement per design mockup. CSV export schema in spec Section 13.
      </p>
    </div>
  );
}
