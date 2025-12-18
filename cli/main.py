import sys
import os

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from core.inference import run_inference


def main():
    if len(sys.argv) < 2:
        print('Usage: python cli/main.py "your prompt here"')
        return

    prompt = sys.argv[1]
    output = run_inference(prompt)

    print("\n--- AI OUTPUT ---\n")
    print(output)


if __name__ == "__main__":
    main()
