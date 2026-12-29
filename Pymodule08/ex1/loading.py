import numpy
from importlib.util import find_spec
from importlib.metadata import version
from importlib.machinery import ModuleSpec


def install_dependencies():
    print()
    print("Dependencies are not installed")
    print()
    print("To install it with pip run: ")
    print("pip install -r requirements.txt")
    print()
    print("to install it with poetry run:")
    print("poetry run python loading.py")


if __name__ == '__main__':
    status: int = 1
    required_modules: dict[str, list[str]] = {
        "pandas": ["Data manipulation ready", "Data manipulation not ready"],
        "numpy": ["Numerical computation ready",
                  "Numerical computation not ready"],
        "requests": ["Network access ready", "Network access not ready"],
        "matplotlib": ["Visualization ready", "Visualization not ready"]
    }
    print("LOADING STATUS: Loading programs...")
    for mod, msg in required_modules.items():
        module = find_spec(mod)
        if not module:
            error = msg[-1]
            print(f"[Error] {mod} {error}")
            status = 1
            break
        if module:
            status = 0
            valid = msg[1]
            print(f"[OK] {mod} ({version(module.name)}) - {valid}")

    if status == 1:
        install_dependencies()
