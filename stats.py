def get_num_words(text):
    num_words = 0
    for t in text.split():
        num_words += 1
    return num_words
