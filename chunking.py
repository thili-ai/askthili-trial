def split_table(text, size=500):
    """Split a Markdown table into pieces of about `size` characters."""
    lines = text.strip().splitlines()
    pieces, buf = [], lines[:2]
    for row in lines[2:]:
        if len("\n".join(buf + [row])) > size + 20:
            pieces.append("\n".join(buf))
            buf = []
        buf.append(row)
    pieces.append("\n".join(buf))
    return pieces
