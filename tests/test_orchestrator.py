import asyncio

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.core.orchestrator import Orchestrator

code = """
import os

def bad(x):
    for i in range(len(x)):
        for j in range(len(x)):
            if x[i] == x[j]:
                print("dup")

password = "123456"
"""

async def main():
    orch = Orchestrator()
    result = await orch.analyze(code)
    print(result)

asyncio.run(main())