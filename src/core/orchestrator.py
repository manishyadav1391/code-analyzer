import asyncio
from src.agents.quality_agent import QualityAgent
from src.agents.security_agent import SecurityAgent
from src.agents.supervisor import Supervisor
from src.codegen.patch_generator import PatchGenerator
from src.codegen.validator import PatchValidator
from src.codegen.diff import DiffGenerator


class Orchestrator:

    def __init__(self):
        self.quality_agent = QualityAgent()
        self.security_agent = SecurityAgent()
        self.supervisor = Supervisor()
        self.patch_generator = PatchGenerator()
        self.validator = PatchValidator()
        self.diff_generator = DiffGenerator()

    async def analyze(self, code: str):
        loop = asyncio.get_event_loop()

        # Run in parallel (IMPORTANT)
        quality_task = loop.run_in_executor(None, self.quality_agent.analyze, code)
        security_task = loop.run_in_executor(None, self.security_agent.analyze, code)

        quality_result, security_result = await asyncio.gather(
            quality_task,
            security_task
        )

        combined = {
            "quality": quality_result,
            "security": security_result
        }

        final_report = self.supervisor.merge(combined)
        findings = final_report.get("findings")

      
        if not findings:
            findings = final_report.get("fallback", [])
            final_report["findings"] = findings

        patches = self.generate_patches(code, findings)

        return {
            "report": final_report,
            "patches": patches
        }

    def generate_patches(self, code: str, findings: list):
        # FIX 3: Filter low severity issues
        important_findings = [f for f in findings if f.get("severity") != "low"]
        
        if not important_findings:
            return []

        # FIX 1: Generate one combined patch
        patch = self.patch_generator.generate(code, important_findings)
        
        patches = []
        if "fixed_code" in patch:
            validation = self.validator.validate(patch["fixed_code"])
            diff = self.diff_generator.generate(code, patch["fixed_code"])

            patch["validation"] = validation
            patch["diff"] = diff
            patches.append(patch)
        elif "error" in patch:
            patches.append(patch)

        return patches