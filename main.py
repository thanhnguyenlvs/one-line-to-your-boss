import os

LINE = (
    "Loved watching my idea get promoted in Tuesday's all-hands — slide 4, "
    "my exact wording, your name on it, and somehow my raise became your "
    "nephew's new title."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
