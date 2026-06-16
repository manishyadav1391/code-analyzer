# test_quality_agent.py
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.agents.quality_agent import QualityAgent

code = """
def bad(x):
    for i in range(len(x)):
        for j in range(len(x)):
            if x[i] == x[j]:
                print("dup")
"""

agent = QualityAgent()
result = agent.analyze(code)

print(result)