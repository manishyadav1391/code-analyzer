export default function FindingsList({ findings }: any) {
  const safeFindings = findings || [];

  return (
    <div>
      <h2 className="text-xl font-semibold">Findings</h2>

      {safeFindings.length === 0 ? (
        <p className="text-gray-500 my-2">No findings available.</p>
      ) : (
        safeFindings.map((f: any, i: number) => (
          <div key={i} className="border p-3 my-2 rounded">
            <p><strong>Type:</strong> {f.type}</p>
            <p><strong>Severity:</strong> {f.severity}</p>
            <p><strong>Line:</strong> {f.line}</p>
            <p><strong>Message:</strong> {f.message}</p>
          </div>
        ))
      )}
    </div>
  );
}