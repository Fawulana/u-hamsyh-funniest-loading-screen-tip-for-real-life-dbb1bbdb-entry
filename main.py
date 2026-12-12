"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Date your leftovers, or you'll be carbon-dating "
    "the chicken you swore you'd eat tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
