from stats import word_count, letter_count, sorted_letter_count
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1]
    book_text = get_book_text(filepath)
    letter_count_dict = letter_count(book_text)
    words = word_count(book_text)
    sorted_letters = sorted_letter_count(letter_count_dict[1])

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath[:]}...")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for letter in sorted_letters:
        if letter['name'].isalpha() and letter['num'] != 0:
            print(f"{letter['name']}: {letter['num']}")
    print("============= END ===============")
    

main()