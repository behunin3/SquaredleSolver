import string

words = []
for letter in string.ascii_lowercase:
    base = "raw/cleaned_words_"
    file = f'{base}{letter}.txt'

    with open(file, 'r') as f:
        lines = f.readlines()

    words.extend(lines)
    # valid_words = []
    # for line in lines:
    #     line = line.strip()
    #     if len(line) > 3:
    #         valid_words.append(line+"\n")

with open(f"clean/words.txt", 'w') as f:
    for word in words:
        f.write(word)