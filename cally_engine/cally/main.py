# Entry point for the Cally interpreter
import sys
from cally.interpreter import run_cally_script

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <script.cally>")
        return
    script_path = sys.argv[1]
    with open(script_path, 'r') as f:
        source = f.read()
    run_cally_script(source)

if __name__ == "__main__":
    main()
