# src/tests/test_maze.py
import importlib
import os
import sys
import json
import pytest

# S'assurer que le répertoire src et src/api sont dans sys.path pour les imports
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "src")
SRC_API = os.path.join(SRC, "api")
if SRC not in sys.path:
    sys.path.insert(0, SRC)
if SRC_API not in sys.path:
    sys.path.insert(0, SRC_API)


print("ROOT:", ROOT)
print("SRC:", SRC)
print("SRC_API:", SRC_API)


