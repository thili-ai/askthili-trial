from chunking import split_table

TABLE = "| Code | Meaning |\n|---|---|\n" + "\n".join(f"| ERR-{n} | something went wrong here |" for n in range(4400, 4440))


def test_every_piece_keeps_the_header():
    pieces = split_table(TABLE, size=300)
    assert len(pieces) > 1
    assert all(p.startswith("| Code | Meaning |") for p in pieces)
