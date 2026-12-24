"""Cat Crime Scene: Wordless Comedy entry.

Writes the wordless illustration (proud cat, paw resting on the overturned
flowerpot it clearly knocked over, soil on its face, leaves on its head)
to /output/entry.png. Deterministic, no network.
"""
import os
import shutil

def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"missing illustration: {src}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    # Sanity: the gate accepts at most 1 MiB; fail loudly rather than ship big.
    size = os.path.getsize("/output/entry.png")
    if size > 1_048_576:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")

if __name__ == "__main__":
    main()
