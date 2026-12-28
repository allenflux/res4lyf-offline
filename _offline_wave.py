"""Lazy native PyWavelets. Cython imports its own pywt namespace."""
def get_pywt():
    import importlib
    import importlib.util
    import sys
    from importlib._bootstrap import _ModuleLockManager
    from pathlib import Path
    with _ModuleLockManager("pywt"):
        if "pywt" in sys.modules or importlib.util.find_spec("pywt") is not None:
            return importlib.import_module("pywt")
        if any(n.startswith("pywt.") for n in tuple(sys.modules)):
            raise ImportError("已有未完成的 PyWavelets 导入，请重启 ComfyUI 再试。")
        init=Path(__file__).resolve().parent/"_vendor"/"pywt"/"__init__.py"
        spec=importlib.util.spec_from_file_location("pywt",init)
        module=importlib.util.module_from_spec(spec)
        sys.modules["pywt"]=module
        try:
            spec.loader.exec_module(module)
        except BaseException:
            for name in tuple(sys.modules):
                if name=="pywt" or name.startswith("pywt."):
                    sys.modules.pop(name,None)
            raise
        return module
