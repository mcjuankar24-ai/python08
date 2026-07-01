import os
import site
import sys


def is_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix


def main() -> None:
    try:
        current_python: str = sys.executable

        if not is_virtual_env():
            print("MATRIX STATUS: You're still plugged in")
            print(f"Current Python: {current_python}")
            print("Virtual Environment: None detected\n")
            print("WARNING: You're in the global environment!")
            print("The machines can see everything you install.\n")
            print("To enter the construct, run:")
            print("python -m venv matrix_env")
            print("source matrix_env/bin/activate # On Unix")
            print("matrix_env\\Scripts\\activate # On Windows\n")
            print("Then run this program again.")
        else:
            env_path: str = sys.prefix
            env_name: str = os.path.basename(env_path)

            site_packages_dirs: list[str] = site.getsitepackages()
            pkg_path: str = (
                site_packages_dirs[0]
                if site_packages_dirs
                else "Unknown"
            )

            print("MATRIX STATUS: Welcome to the construct")
            print(f"Current Python: {current_python}")
            print(f"Virtual Environment: {env_name}")
            print(f"Environment Path: {env_path}\n")
            print("SUCCESS: You're in an isolated environment!")
            print("Safe to install packages without affecting")
            print("the global system.\n")
            print("Package installation path:")
            print(f"{pkg_path}")

    except Exception as e:
        print(f"An error occurred protecting the data stream: {e}",
              file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
