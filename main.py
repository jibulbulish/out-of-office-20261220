# SPDX-License-Identifier: MIT
"""Out-of-office reply: the houseplant is technically my manager."""
import os

# One line, 144 characters, and no apology for being away.
LINE = ("Out of office until Monday — I left my inbox with my "
        "houseplant; it has watered itself twice, fired the fern, "
        "and is now technically my manager.")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
