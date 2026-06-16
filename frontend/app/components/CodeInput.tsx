export default function CodeInput({ code, setCode, onAnalyze }: any) {
  return (
    <div className="space-y-2">
      <textarea
        className="w-full h-40 border p-2"
        placeholder="Paste your code here..."
        value={code}
        onChange={(e) => setCode(e.target.value)}
      />
      <button
        onClick={onAnalyze}
        className="bg-blue-500 text-white px-4 py-2 rounded"
      >
        Analyze Code
      </button>
    </div>
  );
}