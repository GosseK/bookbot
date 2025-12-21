def wc(book_text):
    words = book_text.split()
    return len(words)

def num_chars(book_text):
    res = dict()
    for word in book_text.lower().split():
        for char in word:
            if char in res:
                res[char] += 1
            else:
                res[char] = 1

    return res

def sorter(dic):
    return dic["num"]

def sorted_char_count(char_counts):
    sorted_char_counts = []
    char_nums = dict()

    for char in char_counts:
        if char.isalpha():
            char_nums["char"] = char
            char_nums["num"] = char_counts[char]
            sorted_char_counts.append(char_nums)
            #char_nums.clear()
            char_nums = dict()


    sorted_char_counts.sort(reverse = True, key = sorter)
    return sorted_char_counts
    
