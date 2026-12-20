"""Write the entry text: a text message from a dog to its owner.

The joke is the dog's own priorities: a paw-typed apology turns into
a confession that it sat on the phone and ordered 40 tennis balls,
ending on the dog's verdict, "no regrets, only bounce." At
100 characters the line stays well under the 160-character
gate and helps the byte tie-break.
"""

import os

LINE = 'sorry, paw typed this. also i sat on the phone and ordered 40 tennis balls. no regrets, only bounce.'


def main() -> None:
    # Gate: UTF-8, one line, 1-160 characters, not only whitespace.
    # The lowercase, paw-typed voice is deliberate: it reads like a
    # text the dog actually sent, not a caption written about it.
    assert LINE.strip() and 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
