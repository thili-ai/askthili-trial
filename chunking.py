def split_table(text, size=500):
    """Split a Markdown table into pieces of about `size` characters. Every piece keeps the header."""
    lines = text.strip().splitlines()
    header, rows = lines[:2], lines[2:]
    pieces, current = [], []
    for row in rows:
        if current and len("\n".join(header + current + [row])) > size:
            pieces.append("\n".join(header + current))
            current = []
        current.append(row)
    if current:
        pieces.append("\n".join(header + current))
    return pieces
