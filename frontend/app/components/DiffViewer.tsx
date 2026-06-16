export default function DiffViewer({ diff = "" }: any) {
  const lines = diff ? diff.split("\n") : [];

  return (
    <pre className="bg-black text-white p-3 text-sm overflow-x-auto">
      {lines.map((line: string, i: number) => {
        let color = "white";

        if (line.startsWith("+")) color = "green";
        else if (line.startsWith("-")) color = "red";

        return (
          <div key={i} style={{ color }}>
            {line}
          </div>
        );
      })}
    </pre>
  );
}