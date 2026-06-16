from src.tools.linter_tools import run_bandit
from src.core.llm import call_llm
import json


class SecurityAgent:

    def analyze(self, code: str):
        # Step 1: Tool
        security_data = run_bandit(code)

        # Step 2: Prompt
        prompt = f"""
You are a security expert.

Analyze vulnerabilities and return STRICT JSON.

Format:
[
  {{
    "type": "security",
    "severity": "low|medium|high",
    "line": int,
    "message": "..."
  }}
]

Security Data:
{security_data}
"""

        # Step 3: LLM
        response = call_llm(prompt)

        try:
            return json.loads(response)
        except:
            return {"error": "Invalid JSON", "raw": response}