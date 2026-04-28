from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def resolve_path(relative_path: str, must_exist: bool = False) -> Path:
    path = Path(relative_path)

    # If already absolute → return directly
    if path.is_absolute():
        final_path = path
    else:
        final_path = BASE_DIR / path

    if must_exist and not final_path.exists():
        raise FileNotFoundError(f"Path not found: {final_path}")

    return final_path
