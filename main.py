import sys
from stats import wc, num_chars, sorted_char_count

def get_book_text(file):
    with open(file) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print (f"Found {wc(get_book_text(book))} total words.")
    print("----------- Character Count ----------")
    char_counts = num_chars(get_book_text(book))
    
    for x in sorted_char_count(char_counts):
        print(f"{x["char"]}: {x["num"]}")

    print("============= END ===============")

main()