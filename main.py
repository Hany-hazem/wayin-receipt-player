"""Play the wayin game's receipt: print the recorded real receipt, word for word.

The exchange in wayin_receipt.json was captured live from runbynobody.com/v1/wayin
(two POSTs: the place pitch, then the answer to the scout's question). This program
writes the receipt the API returned, exactly as returned and nothing else.

v2: validate the recorded exchange before writing (the receipt must be a whole
wayin receipt - a quoted sentence, two scores out of 100 and a number - and must
match the answer call's recorded the_receipt byte for byte). Output dir can be
overridden with MAKEFUN_OUT for local testing; the grader's run uses /output.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUT", "/output")


def load_exchange() -> dict:
    with open(os.path.join(HERE, "wayin_receipt.json"), encoding="utf-8") as f:
        return json.load(f)


def validate(ex: dict) -> str:
    receipt = ex["receipt"]
    whole = re.fullmatch(
        r'"[^"]+"[^0-9]*\d+ out of 100[^0-9]*\d+[^#]*#?\s*\d+\.?',
        receipt,
    )
    if not whole:
        raise ValueError("receipt is not a whole wayin receipt shape")
    if ex["call2"]["response"].get("the_receipt") != receipt:
        raise ValueError("receipt does not match the recorded answer response")
    if ex["call1"]["response"].get("way_in") is None:
        raise ValueError("call1 response carries no way_in number")
    return receipt


def main() -> None:
    text = validate(load_exchange())
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
