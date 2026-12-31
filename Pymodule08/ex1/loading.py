from importlib.util import find_spec
from importlib.metadata import version
from importlib.machinery import ModuleSpec


def install_dependencies() -> None:
    print()
    print("Dependencies are not installed")
    print()
    print("To install it with pip run: ")
    print("pip install -r requirements.txt")
    print()
    print("to install it with poetry run:")
    print("poetry install")
    print("poetry run python loading.py")


def run() -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import requests
    import numpy as np
    import pandas as ps

    print()
    print("Analyzing Matrix data...")
    res = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        timeout=10
    )

    res.raise_for_status()
    posts = res.json()

    load_table = ps.DataFrame(posts)
    load_table["length"] = load_table["body"].str.len()

    avg: float = float(np.mean(load_table["length"]))
    print(f"Processing {len(load_table)} data points...")
    print(f"Average length: {avg:.2f}")

    print("Generating visualization...")
    filename: str = "matrix_analysis.png"
    plt.hist(load_table["length"])
    plt.savefig(filename)
    plt.close()
    print()
    print("Analysis complete!")
    print(f"Results saved to: {filename}")


if __name__ == '__main__':
    try:
        required_modules: dict[str, list[str]] = {
            "pandas": [
                "Data manipulation ready",
                "Data manipulation not ready"
            ],
            "numpy": [
                "Numerical computation ready",
                "Numerical computation not ready"
            ],
            "requests": ["Network access ready", "Network access not ready"],
            "matplotlib": ["Visualization ready", "Visualization not ready"]
        }
        all_installed: bool = True
        print("LOADING STATUS: Loading programs...")
        for mod, msg in required_modules.items():
            module: ModuleSpec | None = find_spec(mod)
            if not module:
                print(f"[Error] {mod} {msg[1]}")
                all_installed = False
            else:
                print(f"[OK] {mod} ({version(module.name)}) - {msg[0]}")

        if not all_installed:
            install_dependencies()
        else:
            run()
    except Exception as e:
        print(f"Got Exception: {e}")
