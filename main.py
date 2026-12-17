# Smart fridge group-chat line after the fourth 2 AM door opening.
import os

ENTRY = (
    "Fourth visit since 2 AM and you've just stared at the leftover rice "
    "like it owes you money. Eat it, name it, or close me and let us both "
    "finally sleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
