"""make.fun entry: a one-line AI excuse for a 'works on my machine' README."""

import os

ENTRY_TEXT = """I kept it short because the honest version — 'first, become my laptop, down to the haunted .env and three uncommitted fixes' — tested poorly as onboarding."""


def validate(text: str) -> None:
    """Raise ValueError unless text is a valid single-line entry."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for needle in ("laptop", ".env", "uncommitted", "onboarding"):
        if needle not in text:
            raise ValueError(f"entry must mention {needle!r}")


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY_TEXT, "entry must be a single line"
    validate(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
