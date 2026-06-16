# src/tools/linter_tools.py

import subprocess
import json
import tempfile
from typing import Dict, Any, List


# =========================
# Helper: write temp file
# =========================
def _write_temp_file(code: str) -> str:
    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".py",
        mode="w",
        encoding="utf-8"
    )
    temp.write(code)
    temp.close()
    return temp.name


# =========================
# RADON - Complexity
# =========================
def run_radon(code: str) -> List[Dict[str, Any]]:
    file_path = _write_temp_file(code)

    try:
        result = subprocess.run(
            ["python", "-m", "radon", "cc", "-j", file_path],
            capture_output=True,
            text=True
        )

        data = json.loads(result.stdout)

        findings = []
        for func in data.get(file_path, []):
            findings.append({
                "type": "complexity",
                "function": func["name"],
                "complexity": func["complexity"],
                "rank": func["rank"],  # A-F
                "line": func["lineno"],
                "severity": _map_complexity(func["complexity"])
            })

        return findings

    except Exception as e:
        return [{"error": str(e)}]


def _map_complexity(value: int) -> str:
    if value > 15:
        return "high"
    elif value > 8:
        return "medium"
    return "low"


# =========================
# PYLINT - Code Quality
# =========================
def run_pylint(code: str) -> List[Dict[str, Any]]:
    file_path = _write_temp_file(code)

    try:
        result = subprocess.run(
    ["python", "-m", "pylint", file_path, "-f", "json"],
    capture_output=True,
    text=True
)

        data = json.loads(result.stdout or "[]")

        findings = []
        for item in data:
            findings.append({
                "type": "lint",
                "message": item["message"],
                "symbol": item["symbol"],
                "line": item["line"],
                "severity": _map_pylint(item["type"])
            })

        return findings

    except Exception as e:
        return [{"error": str(e)}]


def _map_pylint(pylint_type: str) -> str:
    mapping = {
        "error": "high",
        "warning": "medium",
        "refactor": "low",
        "convention": "low"
    }
    return mapping.get(pylint_type, "low")


# =========================
# BANDIT - Security
# =========================
def run_bandit(code: str) -> List[Dict[str, Any]]:
    file_path = _write_temp_file(code)

    try:
        result = subprocess.run(
    ["python", "-m", "bandit", "-f", "json", file_path],
    capture_output=True,
    text=True
)

        data = json.loads(result.stdout)

        findings = []
        for issue in data.get("results", []):
            findings.append({
                "type": "security",
                "issue": issue["issue_text"],
                "line": issue["line_number"],
                "severity": issue["issue_severity"].lower(),
                "confidence": issue["issue_confidence"].lower()
            })

        return findings

    except Exception as e:
        return [{"error": str(e)}]