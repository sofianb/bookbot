from stats import get_num_words, get_num_chars

def get_book_text(filepath):
    with open(filepath) as f:
        book_contents = f.read()
    return book_contents

def main():
    book_path = "books/frankenstein.txt"
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    num_chars = get_num_chars(book_text)

    print(f"{num_words} words found in the document")

    for char in num_chars:
        print(f"'{char}': {num_chars[char]}")

main()