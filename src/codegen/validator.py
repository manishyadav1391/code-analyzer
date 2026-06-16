import ast


class PatchValidator:

    def validate(self, code: str) -> dict:
        try:
            ast.parse(code)
            return {
                "valid": True,
                "error": None
            }
        except SyntaxError as e:
            return {
                "valid": False,
                "error": str(e)
            }