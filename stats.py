def num_of_words(text):
    words = text.split()
    num_words = len(words)
    return num_words

def get_char_count(text):
    char = {}
    words = text.lower()
    for word in words:
        if word in char:
            char[word] += 1
        else:
            char[word] = 1
    return char

def sort_on(d):
    return d["num"]

def sort_list(dictionary):
    sorted_list = []
    for char in dictionary:
        sorted_list.append({"char": char, "num": dictionary[char]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
