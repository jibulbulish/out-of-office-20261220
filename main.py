# SPDX-License-Identifier: MIT
"""Out-of-office reply: the houseplant is technically my manager.

The joke in one breath: I delegated my inbox to a houseplant,
it watered itself twice, fired the fern for poor performance,
and got promoted over me while I was away. One line, 144
characters, no apology and no return-date grovelling.
"""
import os

# Management is me; the fern never stood a chance.
# The plant now approves my leave requests, apparently.
LINE = ("Out of office until Monday — I left my inbox with my "
        "houseplant; it has watered itself twice, fired the fern, "
        "and is now technically my manager.")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
