import subprocess
import sys


def main():

    print("=" * 50)
    print("      UNIVERSAL AI GESTURE CONTROLLER")
    print("=" * 50)
    print()

    print("Starting controller...")
    print()

    subprocess.run(
        [sys.executable, "hand_test.py"]
    )


if __name__ == "__main__":
    main()