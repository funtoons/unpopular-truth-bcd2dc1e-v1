import os

SENTENCE = 'The friend you text "we should catch up" twice a year isn\'t busy; you\'re both protecting a friendship that ended three years ago.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
