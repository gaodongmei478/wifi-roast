"""Write this entry's one line to /output/entry.txt."""

import os

LINE = (
    "My router has five bars of confidence and zero follow-through: "
    "it ghosts me the second I say 'let me share my screen.'"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
