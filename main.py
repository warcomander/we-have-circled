import os

# Six meetings of "circle back" and the mug finally collects:
# they have circled, they are back, and it is still empty.
TEXT = "3:04. Six meetings, you said 'circle back' in every one. We have circled. We're back. I'm still empty. Refill."


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
