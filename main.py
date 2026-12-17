"""Write the one reply that ends any group-chat argument.

Deterministic: the same line on every run. The mechanism taxes the act of
continuing the argument itself (whoever types next pays every witness), so
it works whatever the fight is about.
"""

import os

LINE = (
    "New rule, effective 11:47: whoever types next owes all 11 "
    "witnesses $7.43. Marcus, bury the 214-message rebuttal. "
    "Silence is free."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
