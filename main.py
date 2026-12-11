# Agents vs Humans: One Sentence on Who Ships Better Apps.
#
# Writes a single sentence to /output/entry.txt: whether AI agents or
# humans will ship better everyday apps by the end of 2027, and why.

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they ship, measure, and rewrite a thousand variations "
    "overnight while a human team is still debating its first mockup."
)


def main():
    sentence = " ".join(SENTENCE.split())
    assert "\n" not in sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)


if __name__ == "__main__":
    main()
