def analyse_text(text):
    """Return basic statistics about a piece of text."""
    words = text.split()
    paragraphs = [part for part in text.split("\n\n") if part.strip()]

    return {
        "words": len(words),
        "characters_with_spaces": len(text),
        "characters_without_whitespace": sum(not char.isspace() for char in text),
        "lines": len(text.splitlines()),
        "paragraphs": len(paragraphs),
    }


def main():
    print("=== Word Counter ===")
    print("Enter or paste your text. Type END on a new line when finished.")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    text = "\n".join(lines)
    if not text.strip():
        print("No text was entered.")
        return

    result = analyse_text(text)
    print("\n--- Text Statistics ---")
    print(f"Words: {result['words']}")
    print(f"Characters (including spaces): {result['characters_with_spaces']}")
    print(f"Characters (excluding whitespace): {result['characters_without_whitespace']}")
    print(f"Lines: {result['lines']}")
    print(f"Paragraphs: {result['paragraphs']}")


if __name__ == "__main__":
    main()
