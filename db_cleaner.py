import os
import string
from wordfreq import zipf_frequency

def read_words(file):
    with open(file, 'r') as f:
        words = f.readlines()
    return words

def remove_short_words():
    for letter in string.ascii_lowercase:
        base = "landing/scrabble_words_"
        file = f'{base}{letter}.txt'

        with open(file, 'r') as f:
            lines = f.readlines()

        valid_words = []
        for line in lines:
            line = line.strip()
            if len(line) > 3:
                valid_words.append(line+"\n")

        with open(f"raw/cleaned_words_{letter}.txt", 'w') as f:
            for word in valid_words:
                f.write(word)

def write_words(words, file):
    with open(file, 'w') as f:
            for word in words:
                f.write(word)

def remove_infrequent_words():
    words = read_words('clean/words.txt')
    filtered_words = []
    for word in words:
        freq = zipf_frequency(word, "en")  # English frequency
        if freq > 1.5:  # threshold
            filtered_words.append(word)

    write_words(filtered_words, f"clean/frequent_words.txt")


remove_infrequent_words()