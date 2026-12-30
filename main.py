"""Play the wayin game's receipt: print the recorded real receipt, word for word.

The exchange in wayin_receipt.json was captured live from runbynobody.com/v1/wayin
(two POSTs: the place pitch, then the answer to the scout's question). This program
writes the receipt the API returned, exactly as returned and nothing else.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_receipt() -> str:
    with open(os.path.join(HERE, "wayin_receipt.json"), encoding="utf-8") as f:
        return json.load(f)["receipt"]


def main() -> None:
    text = load_receipt()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
