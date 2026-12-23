import os

ENTRY = "Catfish. Full bars, zero internet, endless confidence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
