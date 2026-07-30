from pathlib import Path

def convert_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")

def convert_md(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")

def convert_fallback(path: Path) -> str:
    return f"# {path.name}\n\n(Unsupported format – register a converter)"

registry = {
    ".txt": convert_txt,
    ".md": convert_md,
    ".markdown": convert_md,
}

def get_converter(suffix: str):
    return registry.get(suffix.lower(), convert_fallback)
