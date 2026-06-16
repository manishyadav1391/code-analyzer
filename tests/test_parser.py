# test_parser.py

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.parser.ast_extractor import CodeParser

code = """
import os

class User:
    def __init__(self, name):
        self.name = name

def add(a, b):
    return a + b
"""

parser = CodeParser()
result = parser.parse(code)

from pprint import pprint
pprint(result)