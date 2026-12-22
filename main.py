import os

TEXT = (
    "Sorry, I read it balancing a laundry basket on one hip, answered you "
    "out loud to a pair of socks, and my brain filed that under 'handled'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
