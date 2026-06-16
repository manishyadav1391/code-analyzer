import difflib


class DiffGenerator:

    def generate(self, original: str, modified: str) -> str:
        original_lines = original.splitlines()
        modified_lines = modified.splitlines()

        diff = difflib.unified_diff(
            original_lines,
            modified_lines,
            fromfile="original.py",
            tofile="modified.py",
            lineterm=""
        )

        return "\n".join(diff)