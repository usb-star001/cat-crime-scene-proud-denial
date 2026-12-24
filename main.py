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
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()
