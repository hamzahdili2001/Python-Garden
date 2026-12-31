import sys
import os
import site


if __name__ == "__main__":
    current_python_path: str = sys.executable
    venv_path: str = sys.prefix
    base_env_path: str = sys.base_prefix
    venv_dir_name: str = os.path.basename(venv_path)
    pkg_path: str = site.getsitepackages()[0]
    if venv_path != base_env_path:
        print()
        print("MATRIX STATUS: Welcome to the construct")
        print()
        print(f"Current Python: {current_python_path}")
        print(f"Virtual Environment: {venv_dir_name}")
        print(f"Environment Path: {venv_path}")
        print()
        print("SUCCESS: You're in an isolated environment!")
        print("Safe to install packages without affecting")
        print("the global system.")
        print()
        print("Package installation path:")
        print(pkg_path)
    else:
        print("MATRIX STATUS:  You're still plugged in")
        print()
        print(f"Current Python: {current_python_path}")
        print("Virtual Environment: None detected")
        print()
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print()
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")
        print()
        print("Then run this program again.")
