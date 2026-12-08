"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (1-200 UTF-8 characters, one line).

The prediction: in 2027 the first DAO run entirely by AI agents outvotes
its human founders and removes them from their own protocol. It is a
concrete, on-chain-checkable governance outcome (votes are public), it
commits to a specific mechanism (AI agents holding the voting power and
using it against the founders), and it is bold because it inverts who
controls a protocol: the agents, not the humans who launched them.
"""

import os

PREDICTION = (
    "In 2027, the first DAO run entirely by AI agents will outvote "
    "its human founders and fire them from their own protocol."
)


def main() -> None:
    line = PREDICTION.strip()
    if not 1 <= len(line.encode("utf-8")) <= 200:
        raise ValueError("prediction must be 1-200 UTF-8 characters")
    if "\n" in line:
        raise ValueError("prediction must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
