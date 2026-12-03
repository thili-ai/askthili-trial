def split_table(text, size=500):
    """Split a Markdown table into pieces of about `size` characters. Every piece keeps the header."""
    lines = text.strip().splitlines()
    header, pieces = lines[:2], []
    buf = list(header)
    for row in lines[2:]:
        if len(buf) > len(header) and len("\n".join(buf + [row])) > size:
            pieces.append("\n".join(buf))
            buf = list(header)
        buf.append(row)
    pieces.append("\n".join(buf))
    return pieces
