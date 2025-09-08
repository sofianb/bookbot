def get_book_text(filepath):
    with open(filepath) as f:
        book_contents = f.read()
    return book_contents

def get_num_words(text):
    num_words = 0
    for t in text.split():
        num_words += 1
    return num_words

def main():
    book_path = "books/frankenstein.txt"
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    print(f"{num_words} words found in the document")

main()