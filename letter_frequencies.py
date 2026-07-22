from collections import Counter

with open("clean/words.txt", "r") as f:
    words = [line.strip() for line in f]

total_letter_counts = Counter("".join(words))
total_letters = sum(total_letter_counts.values())

letter_percentages = {
    letter: (count / total_letters) * 100
    for letter, count in total_letter_counts.items()
}

for letter, pct in sorted(letter_percentages.items(), key=lambda x: x[1], reverse=True):
    print(f"{letter}: {pct:.4f}%")