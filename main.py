import os

LINE = (
    "Reproduce it twice in the failing environment before touching "
    "code, then change one thing at a time: if you cannot make it "
    "fail on demand, you cannot prove you fixed it."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
