from typing import List, Dict
from src.core.llm import call_llm
import json


class Supervisor:

    def merge(self, results: Dict) -> Dict:
        findings = []

        # Step 1: collect
        for agent_name, issues in results.items():
            if isinstance(issues, list):
                for issue in issues:
                    issue["source"] = agent_name
                    findings.append(issue)

        # Step 2: normalize + dedup
        findings = self._normalize(findings)
        findings = self._deduplicate(findings)

        # FIX 4: Remove LLM from supervisor (rule-based)
        return {
            "summary": {
                "total": len(findings)
            },
            "findings": findings
        }

    # =========================
    def _normalize(self, findings: List[Dict]) -> List[Dict]:
        for f in findings:
            f.setdefault("type", "unknown")
            f.setdefault("severity", "low")
            f.setdefault("line", 0)
            f.setdefault("message", "")
        return findings

    # =========================
    def _deduplicate(self, findings: List[Dict]) -> List[Dict]:
        seen = set()
        unique = []

        for f in findings:
            key = (f["line"], f["message"])
            if key not in seen:
                seen.add(key)
                unique.append(f)

        return unique

    # =========================
    # 🔥 LLM INTELLIGENCE LAYER
    # =========================
    def _llm_enhance(self, findings: List[Dict]) -> Dict:

        prompt = f"""
You are a senior software architect.

You are given code issues from multiple agents.

Tasks:
1. Merge related issues
2. Prioritize (security > performance > quality)
3. Improve descriptions
4. Return clean JSON

FORMAT:
{{
  "summary": {{
    "total": int,
    "high": int,
    "medium": int,
    "low": int
  }},
  "findings": [
    {{
      "type": "...",
      "severity": "...",
      "line": int,
      "message": "...",
      "source": "...",
      "priority": int
    }}
  ]
}}

INPUT:
{findings}

IMPORTANT:
- RETURN ONLY JSON
"""

        response = call_llm(prompt)

        try:
            return json.loads(response)
        except:
            return {
                "error": "LLM failed",
                "raw": response,
                "fallback": findings
            }