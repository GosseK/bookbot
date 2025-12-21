def wc(book_text):
    words = book_text.split()
    return len(words)

def num_chars(book_text):
    counts = {}
    for char in book_text.lower():
        counts[char] = counts.get(char, 0) + 1

    return counts

def sorted_char_count(char_counts):
    sorted_char_counts = []

    for char, count in char_counts.items():
        if char.isalpha():
            sorted_char_counts.append({"char": char, "num": count})

    sorted_char_counts.sort(reverse=True, key=lambda d: d["num"])
    return sorted_char_counts
    
