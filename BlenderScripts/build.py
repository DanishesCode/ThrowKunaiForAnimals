"""Build runner (SA-4). Headless:
    blender -b --factory-startup --python BlenderScripts/build.py -- <Id> [<Id> ...] [--norender] [--list]
    blender -b --factory-startup --python BlenderScripts/build.py -- --module Animals/farm.py
Every module in BlenderScripts/<Category>/*.py exposes REGISTRY = {id: builder}; builder() returns a kv.Model.
"""
import importlib.util, os, sys, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "_lib"))
import kunai_voxel as kv  # noqa: E402


def load_registry(only_module=None):
    reg = {}
    for cat in sorted(os.listdir(HERE)):
        d = os.path.join(HERE, cat)
        if cat.startswith("_") or not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".py") or fn.startswith("_"):
                continue
            rel = f"{cat}/{fn}"
            if only_module and rel != only_module:
                continue
            spec = importlib.util.spec_from_file_location(f"kvmod_{cat}_{fn[:-3]}", os.path.join(d, fn))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            for k, v in getattr(mod, "REGISTRY", {}).items():
                reg[k] = v
    return reg


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    norender = "--norender" in argv
    module = argv[argv.index("--module") + 1] if "--module" in argv else None
    ids = [a for a in argv if not a.startswith("--") and a != module]
    reg = load_registry(module)
    if "--list" in argv:
        print("KV_LIST", " ".join(sorted(reg)))
        return
    if module and not ids:
        ids = list(reg)
    bad = []
    for i in ids:
        if i not in reg:
            print("KV_UNKNOWN", i); bad.append(i); continue
        try:
            kv.reset_scene()
            m = reg[i]()
            st = m.finish(render_it=not norender)
            if st["gate"] != "PASS":
                bad.append(i)
        except Exception:
            traceback.print_exc()
            print("KV_ERROR", i); bad.append(i)
    print("KV_DONE ok=%d bad=%s" % (len(ids) - len(bad), bad))


main()
