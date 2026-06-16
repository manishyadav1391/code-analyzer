import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.tools.linter_tools import run_radon, run_pylint, run_bandit





code = """
import os

def bad_function(x):
    for i in range(len(x)):
        for j in range(len(x)):
            if x[i] == x[j]:
                print("duplicate")

password = "123456"
"""

print("RADON:", run_radon(code))
print("PYLINT:", run_pylint(code))
print("BANDIT:", run_bandit(code))