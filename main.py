import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = [f for f in os.listdir(inp) if f.endswith(".in")][0]
with open(os.path.join(inp, name), "rb") as fh:
    data = fh.read()

if len(data) < 2000:
    parts = []
    letter = 97
    count = 0
    for ch in data:
        if 97 <= ch <= 122:
            if count:
                parts.append(bytes((letter,)) * count)
            letter = ch
            count = 0
        elif 48 <= ch <= 57:
            count = count * 10 + ch - 48
    if count:
        parts.append(bytes((letter,)) * count)
    answer = b"".join(parts) + b"\n"
else:
    letters = b"abcdefghijklmnopqrstuvwxyz"
    idx = data.translate(bytes.maketrans(letters, bytes(range(26))),
                         b"0123456789\n")
    toks = data.translate(bytes.maketrans(letters, b" " * 26)).split()
    rows = {str(n).encode(): [bytes((97 + k,)) * n for k in range(26)]
            for n in range(64)}
    get = rows.get
    singles = [bytes((97 + k,)) for k in range(26)]
    answer = b"".join(
        row[k] if (row := get(tok)) is not None else singles[k] * int(tok)
        for k, tok in zip(idx, toks)
    ) + b"\n"

os.makedirs(out, exist_ok=True)
with open(os.path.join(out, name[:-3] + ".out"), "wb") as fh:
    fh.write(answer)
