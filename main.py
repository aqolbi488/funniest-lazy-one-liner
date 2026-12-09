"""Write one lazy one-liner to /output/entry.txt."""

import os

LINE = (
    "On Sunday at noon, Rina watched her phone hit 2% from the couch and "
    "texted her brother in the kitchen to bring the charger she was "
    "already sitting on rather than lift one leg."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
