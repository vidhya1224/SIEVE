import { useParams } from "react-router-dom";

export function SwipeDeckPage() {
  const { id } = useParams();

  return (
    <div className="min-h-screen p-8">
      <h1 className="text-2xl font-medium mb-4">Sieve · Swipe deck</h1>
      <p className="text-gray-600 mb-2">Session: {id}</p>
      <p className="text-gray-600">
        Screen 2. Three-column layout: passed pile, active card, shortlist pile.
      </p>
      <p className="mt-4 text-sm text-gray-500">
        TODO: implement card stack + hold-overlay interaction (spec Section 12).
      </p>
    </div>
  );
}
