from pathlib import Path
from .registry import get_converter

def convert(path_str: str) -> str:
    path = Path(path_str)
    if not path.exists():
        return f"File not found: {path}"
    converter = get_converter(path.suffix)
    md = converter(path)
    # Structure-preserving post-process stub
    return md.strip() + "\n"
