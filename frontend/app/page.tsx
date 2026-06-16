"use client";

import { useState } from "react";
import axios from "axios";
import CodeInput from "../app/components/CodeInput";
import FindingsList from "../app/components/FindingsList";
import PatchViewer from "../app/components/PatchViewer";

export default function Home() {
  const [code, setCode] = useState("");
  const [result, setResult] = useState<any>(null);

  const analyzeCode = async () => {
    const res = await axios.post("http://127.0.0.1:8000/analyze", {
      code,
    });
    setResult(res.data);
  };

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-bold">AI Code Analyzer</h1>

      <CodeInput code={code} setCode={setCode} onAnalyze={analyzeCode} />

      {result && (
        <>
          <FindingsList findings={result.report.findings} />
          <PatchViewer patches={result.patches} />
        </>
      )}
    </div>
  );
}