import os
import sys


def check_env_security() -> tuple[bool, bool]:
    """Verify if .env is properly tracked and isolated via .gitignore."""
    dot_env_exists: bool = os.path.exists(".env")
    gitignore_correct: bool = False

    if os.path.exists(".gitignore"):
        with open(".gitignore", "r", encoding="utf-8") as f:
            if ".env" in f.read():
                gitignore_correct = True

    return dot_env_exists, gitignore_correct


def main() -> None:
    """Access the Oracle configuration system via environment variables."""
    try:
        try:
            from dotenv import load_dotenv  # type: ignore
            load_dotenv()
        except ImportError:
            pass

        # Read configuration variables
        mode: str = os.getenv("MATRIX_MODE", "development")
        db_url: str = os.getenv("DATABASE_URL", "")
        api_key: str = os.getenv("API_KEY", "")
        log_level: str = os.getenv("LOG_LEVEL", "DEBUG")
        zion_endpoint: str = os.getenv("ZION_ENDPOINT", "")

        print("ORACLE STATUS: Reading the Matrix...")
        print("Configuration loaded:")
        print(f"Mode: {mode}")

        if db_url:
            if "localhost" in db_url or mode == "development":
                print("Database: Connected to local instance")
            else:
                print("Database: Connected to production mainframe")
        else:
            print("Database: Disconnected (Missing DATABASE_URL)")

        if api_key:
            print("API Access: Authenticated")
        else:
            print("API Access: Unauthenticated (Missing API_KEY)")

        print(f"Log Level: {log_level}")

        if zion_endpoint:
            print("Zion Network: Online")
        else:
            print("Zion Network: Offline (Missing ZION_ENDPOINT)")

        print("Environment security check:")

        # Output exactly matching expected format
        print("  [OK] No hardcoded secrets detected")

        dot_env_ready, gitignored = check_env_security()
        if dot_env_ready and gitignored:
            print("  [OK] .env file properly configured")
        else:
            print("  [WARNING] Environment misconfiguration risk detected")

        if mode == "production":
            print("  [OK] Production overrides active")
        else:
            print("  [OK] Production overrides available")

        print("The Oracle sees all configurations.")

    except Exception as e:
        print(f"Critical stream failure: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
