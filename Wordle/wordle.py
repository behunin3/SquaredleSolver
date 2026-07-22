from wordfreq import zipf_frequency
import random
import time
from prompt_toolkit import prompt

with open("clean/words.txt", 'r') as f:
    words = [line.strip() for line in f]

words_5 = set()
bonus_words = set()
for word in words:
    if len(word) == 5:
        freq = zipf_frequency(word, "en")  # English frequency
        if freq > 3:  # threshold
            words_5.add(word)
        else:
            bonus_words.add(word)

random.seed(time.time())
chosen_word = random.choice(list(words_5))

yellow = "\033[33m"
green = "\033[92m"
reset = "\033[0m"
# print(f"{green}{chosen_word}{reset}")
known = "#####"
print(known)
game_over = False
num_known = 0
guess_num = 1
while not game_over:
    guess = input()
    if len(guess) != 5:
        while len(guess) != 5:
            guess = input()

    line = ""
    for i, c in enumerate(guess):
        if c == chosen_word[i]:
            line += f"{green}{c}{reset}"
            num_known += 1
        elif c in chosen_word:
            line += f"{yellow}{c}{reset}"
        else:
            line += c
    print(f"\r{line}")
    guess_num += 1
    game_over = (num_known == 5) or (guess_num > 5)
