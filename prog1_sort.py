import re

ukrainian_letters = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"


def sort_key(word):
    first_char = word[0].lower()

    if first_char in ukrainian_letters:
        return (0, word.lower())
    else:
        return (1, word.lower())


def main():
    with open("text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    print("=== ОРИГІНАЛЬНИЙ ТЕКСТ ===")
    print(text)

    words = re.findall(r'\w+', text)

    sorted_words = sorted(words, key=sort_key)

    print("\n=== ВІДСОРТОВАНИЙ СПИСОК ===")
    print(sorted_words)


if __name__ == "__main__":
    main()
