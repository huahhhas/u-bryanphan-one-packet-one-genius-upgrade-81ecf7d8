"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence to /output/entry.txt naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

SENTENCE = (
    "Bloom the flavour packet in hot sesame oil with smashed garlic and "
    "charred scallion whites until the air smells of toasted garlic, then "
    "flood the noodles with broth."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
