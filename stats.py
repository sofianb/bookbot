def get_num_words(text):
    num_words = 0
    for t in text.split():
        num_words += 1
    return num_words

def get_num_chars(text):
    text_dict = {}

    for c in text:
        lowered = c.lower()
        if lowered not in text_dict:
            text_dict[lowered] = 1
        else:
            text_dict[lowered] += 1
            
    return text_dict
