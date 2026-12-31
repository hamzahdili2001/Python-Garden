from importlib.util import find_spec
from importlib.metadata import version
import sys
import os


def validate_config(config: dict[str, str | None]) -> None:
    env_vars: dict[str, str] = {
        "mode": "MATRIX_MODE",
        "database": "DATABASE_URL",
        "API Access": "API_KEY",
        "Log Level": "LOG_LEVEL",
        "Zion Network": "ZION_ENDPOINT"
    }
    if len(config) == len(env_vars):
        for name, env_name in env_vars.items():
            try:
                if os.environ[env_name]:
                    print(f"{name}: {os.getenv(env_name)}")
            except Exception as e:
                print(f"[Warning] {e}: does not exist")
                break
    else:
        print("[Error] environment variables does not match")


def load_env() -> None:
    from dotenv import load_dotenv, dotenv_values
    loaded: bool = load_dotenv()
    print()
    if loaded:
        print("Configuration loaded:")
        config = dotenv_values(".env")
        validate_config(config)
    else:
        print("[Error] no environment variable found")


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
