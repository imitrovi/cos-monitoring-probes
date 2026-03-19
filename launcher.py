import importlib.util
import os
import runpy
from importlib.machinery import ModuleSpec

_real_find_spec = importlib.util.find_spec

def _patched_find_spec(name, package=None):
    spec = _real_find_spec(name, package)

    if name in ("argopy.static", "argopy.static.assets"):
        locs = getattr(spec, "submodule_search_locations", None) if spec else None
        if not locs:
            base = os.path.dirname(__file__)
            candidates = []

            if name == "argopy.static":
                candidates.append(os.path.join(base, "argopy", "static"))
            elif name == "argopy.static.assets":
                candidates.append(os.path.join(base, "argopy", "static", "assets"))

            for p in candidates:
                if os.path.isdir(p):
                    new_spec = ModuleSpec(name, loader=None, is_package=True)
                    new_spec.submodule_search_locations = [p]
                    return new_spec

    return spec

importlib.util.find_spec = _patched_find_spec

base = os.path.dirname(__file__)
script_path = os.path.join(base, "src", "cos_api_test.py")
runpy.run_path(script_path, run_name="__main__")