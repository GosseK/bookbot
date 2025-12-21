import sys
from stats import wc, num_chars, sorted_char_count

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book = sys.argv[1]
    text = get_book_text(book)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print (f"Found {wc(text)} total words")
    print("----------- Character Count ----------")
    char_counts = num_chars(text)
    
    for x in sorted_char_count(char_counts):
        print(f"{x['char']}: {x['num']}")

    print("============= END ===============")

if __name__ == "__main__":
    main()
