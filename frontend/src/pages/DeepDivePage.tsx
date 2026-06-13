import { useParams } from "react-router-dom";

export function DeepDivePage() {
  const { id, cid } = useParams();

  return (
    <div className="min-h-screen p-8">
      <h1 className="text-2xl font-medium mb-4">Sieve · Deep dive</h1>
      <p className="text-gray-600 mb-2">Session: {id} · Candidate: {cid}</p>
      <p className="text-gray-600">
        Screen 3. Full validation hub for one candidate.
      </p>
      <p className="mt-4 text-sm text-gray-500">
        TODO: implement per design mockup.
      </p>
    </div>
  );
}
