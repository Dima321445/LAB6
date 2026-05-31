from urllib.parse import unquote
import pyperclip

def main():
    url = input("Встав URL: ")

    decoded = unquote(url)

    print("\nДекодований URL:")
    print(decoded)

    pyperclip.copy(decoded)
    print("\nСкопійовано в буфер!")


if __name__ == "__main__":
    main()
