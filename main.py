# SPDX-License-Identifier: MIT
"""Out-of-office auto-reply: the houseplant has been promoted."""

import os

# It watered itself twice, fired the fern, and now outranks me.
# 144 characters, one line, no return-date apology anywhere.
LINE = ("Out of office until Monday — I left my inbox with my houseplant; "
        "it has watered itself twice, fired the fern, and is now "
        "technically my manager.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
