from string import ascii_lowercase

def word_count(book_text):

    words = book_text.split()
    #print(f'{len(words)} words found in the document') 
    return len(words)

def letter_count(book_text):
    unique_char_dict = {}
    unique_characters = set([letter for letter in book_text])
    for char in unique_characters:
        unique_char_dict[char] = book_text.lower().count(char)
    
    letter_count = {}
    for letter in ascii_lowercase+' ':
        letter_count[letter] = book_text.lower().count(letter)

    return letter_count, unique_char_dict

def sorted_letter_count(counts:dict):
    #sorted_dict = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
    char_counts = []
    for k,v in counts.items():
        char_counts.append({'name':k, 'num':v})
    
    def sort_on(items):
        return items["num"]
    
    char_counts.sort(reverse=True, key=sort_on)

    return char_counts

