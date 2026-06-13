import { useState } from "react";

export function NewSessionPage() {
  const [jdText, setJdText] = useState("");

  return (
    <div className="min-h-screen p-8">
      <h1 className="text-2xl font-medium mb-4">Sieve · New session</h1>
      <p className="text-gray-600 mb-6">
        Screen 1. Paste a JD, see parsed structure, start swiping.
      </p>
      <textarea
        value={jdText}
        onChange={(e) => setJdText(e.target.value)}
        placeholder="Paste job description here..."
        className="w-full h-64 p-3 border border-gray-300 rounded-md"
      />
      <p className="mt-4 text-sm text-gray-500">
        TODO: implement screen per technical-spec.pdf Section 11 + design mockup.
      </p>
    </div>
  );
}
