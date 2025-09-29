import sys
from stats import (
    num_of_words,
    get_char_count,
    sort_list,
)

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def main():
    book_path = sys.argv[1]
    text = get_book_text(sys.argv[1])
    num_words = num_of_words(text)
    char_dict = get_char_count(text)
    sorts_list = sort_list(char_dict)
    yup = print_report(book_path, num_words, sorts_list)

def print_report(book_path, num_words, sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for letters in sorted_list:
        if not letters["char"].isalpha():
            continue
        print(f"{letters["char"]}: {letters["num"]}")
    print("============= END ===============")

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

main()