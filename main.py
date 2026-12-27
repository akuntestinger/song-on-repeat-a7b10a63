import os

LINE = "Bon Iver's 'Skinny Love' — his voice cracking on the third 'my' got me through washing dishes alone after the breakup, same sink, same song, every night for weeks."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
