from importlib.util import find_spec
from importlib.metadata import version
import sys
import os


def validate_config() -> None:
    env_vars: dict[str, str] = {
        "mode": "MATRIX_MODE",
        "database": "DATABASE_URL",
        "API Access": "API_KEY",
        "Log Level": "LOG_LEVEL",
        "Zion Network": "ZION_ENDPOINT"
    }
    for name, key in env_vars.items():
        value = os.getenv(key)
        if not value:
            print(f"[Warning] {key} is missingWarning {key} is missing")
        elif key in ("DATABASE_URL", "API_KEY"):
            print(f"{name}: configured")
        else:
            print(f"{name}: {value}")


def load_env() -> None:
    from dotenv import load_dotenv, dotenv_values
    load_dotenv()
    print("Configuration loaded:")
    validate_config()


if __name__ == "__main__":
    try:
        print("ORACLE STATUS: Reading the Matrix...")
        print()
        if sys.prefix != sys.base_exec_prefix:
            print("[OK] Virtual Environment: Detected")
            print()
            print("Checking dependencies:")
            required_mod = find_spec("dotenv")
            if not required_mod:
                print("[Error] python-dotenv need to be installed")
            else:
                pkg_name = "python-" + required_mod.name
                mod_version = version(pkg_name)
                print(
                    f"[OK] {required_mod.name} ({mod_version}) - ready"
                )
                load_env()
        else:
            print()
            print("[Error] Virtual Environment: None detected")
            print()
            print("To enter the oracle, run: ")
            print("python -m venv oracle_venv")
            print("source oracle_env/bin/activate # On Unix")
            print("oracle_env\\Scripts\\activate # On Windows")
            print()
            print("Then run this program again.")
    except Exception as e:
        print(f"Got Exception: {e}")
