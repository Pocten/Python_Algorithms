import importlib.util
from pathlib import Path


def load(folder, name):
    """The task folders have spaces in their names, so the module is loaded by its path (a fresh copy every time)."""
    spec = importlib.util.spec_from_file_location(name, Path(__file__).parent.parent / folder / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
