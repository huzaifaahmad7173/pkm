import importlib.metadata as m
import sys

try:
    print(m.version("pyyaml"))
except m.PackageNotFoundError:
    print("pyyaml is not installed")
    sys.exit(1)
