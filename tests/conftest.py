"""Test helpers for importing the top-level scripts of this repository."""
import importlib.util
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def load_script(filename, module_name=None):
    """Import a top-level script by file name.

    Needed because several scripts have names that are not valid Python
    identifiers (e.g. ``c-cipher-encryption.py``).
    """
    module_name = module_name or filename.replace(".py", "").replace("-", "_")
    if module_name in sys.modules:
        return sys.modules[module_name]
    spec = importlib.util.spec_from_file_location(module_name, REPO_ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module
