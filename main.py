from stats import get_book_text, get_words, get_chars, get_dict_list
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    path_to_book = sys.argv[1]
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_book}...")
    print("----------- Word Count ----------")
    print(f"Found {get_words(path_to_book)} total words")
    print("--------- Character Count -------")
    print(get_dict_list(get_chars(path_to_book)))
    print("============= END ===============")
main()
