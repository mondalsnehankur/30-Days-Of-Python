from examples.pip_demo import main as pip_main
from examples.package_demo import main as package_main
from examples.requests_demo import read_text_url, read_json_api
from solutions.day20_solutions import run_offline_demo

if __name__ == "__main__":
    print("=" * 60)
    print("DAY 20 — PYTHON PIP & PACKAGE MANAGER")
    print("=" * 60)

    pip_main()

    print("\n" + "=" * 60)
    package_main()

    print("\n" + "=" * 60)
    read_text_url()
    read_json_api()

    print("\n" + "=" * 60)
    run_offline_demo()
