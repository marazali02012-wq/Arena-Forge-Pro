from hashlib import sha256

BASE = "80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d"
FAST = "297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667"
CSS_START = 74037545
JS_START = 74231373
STOCK_LENGTH = 87530445
FAST_LENGTH = 87530444

def digest(data):
    return sha256(data).hexdigest()

def unique_swap(block, edits):
    for previous, replacement in edits:
        if block.count(previous) != 1:
            raise ValueError("Ambiguous presentation anchor")
        block = block.replace(previous, replacement, 1)
    return block

def apply(data, reverse=False):
    """Transform only the two pinned result-UI spans; never edit an input in place."""
    expected = (FAST, FAST_LENGTH) if reverse else (BASE, STOCK_LENGTH)
    if (digest(data), len(data)) != expected:
        raise ValueError("Unexpected Arena candidate")
    css_end = CSS_START + 123
    js_start = JS_START
    js_end = js_start + (727 if reverse else 728)
    css = ((b".45s", b".2s"), (b".35s", b".02s"), (b"*.08s", b"*.012s"))
    js = ((b"dur=650", b"dur=220"), (b"dur+120", b"dur+60"))
    if reverse:
        css, js = tuple((b, a) for a, b in css), tuple((b, a) for a, b in js)
    patched = (data[:CSS_START] + unique_swap(data[CSS_START:css_end], css)
               + data[css_end:js_start] + unique_swap(data[js_start:js_end], js)
               + data[js_end:])
    target = (BASE, STOCK_LENGTH) if reverse else (FAST, FAST_LENGTH)
    if (digest(patched), len(patched)) != target:
        raise ValueError("Unexpected reward UI output")
    return patched

if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    output = apply(args.input.read_bytes(), args.reverse)
    with args.output.open("xb") as stream:
        stream.write(output)
