from src.tools.linter_tools import run_radon, run_pylint
from src.core.llm import call_llm
import json


class QualityAgent:

    def analyze(self, code: str):
        # Step 1: Run tools
        complexity = run_radon(code)
        lint = run_pylint(code)

        # Step 2: Build prompt
        prompt = f"""
You are a code quality expert.

Analyze the following data and return issues in STRICT JSON format.

Rules:
- Only return JSON
- No explanation text
- Format:
[
  {{
    "type": "complexity|lint",
    "severity": "low|medium|high",
    "line": int,
    "message": "..."
  }}
]

Complexity Data:
{complexity}

Lint Data:
{lint}
"""

        # Step 3: Call LLM
        response = call_llm(prompt)

        # Step 4: Parse JSON safely
        try:
            return json.loads(response)
        except:
            return {"error": "Invalid JSON from LLM", "raw": response}