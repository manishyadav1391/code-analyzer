import DiffViewer from "./DiffViewer";
import { useState } from "react";

export default function PatchViewer({ patches }: any) {
  const [decisions, setDecisions] = useState<any>({});
  const safePatches = patches || [];

  const handleDecision = (index: number, decision: string) => {
    setDecisions({ ...decisions, [index]: decision });
  };

  return (
    <div>
      <h2 className="text-xl font-semibold">Patches</h2>

      {safePatches.length === 0 ? (
        <p className="text-gray-500 my-2">No patches generated.</p>
      ) : (
        safePatches.map((p: any, i: number) => (
          <div key={i} className="border p-4 my-3 rounded">
            {p.error ? (
              <div className="text-red-500 mb-2">
                <p><strong>Error generating patch:</strong> {p.error}</p>
              </div>
            ) : (
              <DiffViewer diff={p.diff} />
            )}

            <div className="flex gap-2 mt-2">
              <button
                onClick={() => handleDecision(i, "accepted")}
                className="bg-green-500 text-white px-3 py-1 rounded disabled:opacity-50"
                disabled={!!p.error}
              >
                Accept
              </button>

              <button
                onClick={() => handleDecision(i, "rejected")}
                className="bg-red-500 text-white px-3 py-1 rounded disabled:opacity-50"
                disabled={!!p.error}
              >
                Reject
              </button>
            </div>

            <p className="mt-2 text-sm">
              Decision: {decisions[i] || "Pending"}
            </p>
          </div>
        )))}
    </div>
  );
}