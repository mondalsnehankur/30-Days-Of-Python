import importlib.util
import subprocess
import sys

def check_package(name):
    available = importlib.util.find_spec(name) is not None
    print(f"{name}: {'installed' if available else 'not installed'}")
    return available

def show_pip_version():
    result = subprocess.run(
        [sys.executable, "-m", "pip", "--version"],
        capture_output=True,
        text=True
    )
    print("PIP:", result.stdout.strip())

def main():
    print("=== PIP DEMONSTRATION ===")
    show_pip_version()

    for package in ["requests", "numpy", "pandas", "bs4"]:
        check_package(package)

    print("\nUseful commands:")
    print(f"{sys.executable} -m pip list")
    print(f"{sys.executable} -m pip show requests")
    print(f"{sys.executable} -m pip freeze")

if __name__ == "__main__":
    main()
