from src.core.llm import call_llm
import json


class PatchGenerator:

    def generate(self, code: str, findings: list):
        # FIX 2: Limit input size
        code = code[:2000]
        findings = findings[:5]

        prompt = f"""
You are an expert Python engineer.

Fix ALL issues in the code.

RULES:
- Modify minimal lines
- Do NOT rewrite full file
- Combine fixes into ONE patch

ISSUES:
{findings}

CODE:
{code}

RETURN JSON:
{{
  "fixed_code": "...",
  "summary": "...",
  "risk": "low|medium|high"
}}
"""

        response = call_llm(prompt)

        try:
            return json.loads(response)
        except:
            return {
                "error": "Invalid JSON",
                "raw": response
            }