import sys
from .pipeline import convert

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m md_forge <file>")
        sys.exit(1)
    path = sys.argv[1]
    print(convert(path))

if __name__ == "__main__":
    main()
