from cell import Cell
import time
from collections import Counter
from wordfreq import zipf_frequency
import pygtrie
import csv
import datetime
import os

class Squaredle:
    def __init__(self, height: int, width: int, num_words: int, word_counts: dict):
        self.height = height
        self.width = width
        self.board = [[Cell() for _ in range(width)] for _ in range(height)]
        self.known_starts = False
        self.known_contains = False
        self.num_words = num_words
        self.word_counts = word_counts
        self.words = self.get_words()
        self.unfound_word_counts = word_counts
        self.found_words = set()
        self.max_length = max(word_counts.keys())

    def print(self):
        for i in range(self.height):
            line = []
            for j in range(self.width):
                line.append(self.board[i][j])
            print(line)

    def fill_in_board(self):
        self.all_letters = []
        for i in range(self.height):
            for j in range(self.width):
                value = input(f"Letter for cell at {i} {j}: ")
                value = value.strip().lower()
                self.board[i][j].set_letter(value)
                self.all_letters.append(value)

    def fill_in_board_noninput(self, letters):
        self.all_letters = letters
        for i in range(self.height):
            for j in range(self.width):
                idx = i*self.width + j
                value = letters[idx]
                if value is not None:
                    value = value.strip().lower()
                self.board[i][j].set_letter(value)

    def get_words(self):
        with open(f"clean/words.txt", 'r') as f:
            words = [line.strip() for line in f]
        return words
    
    def filter_possible_words(self):
        word_counters = [(word, Counter(word)) for word in self.words]
        available = Counter(self.all_letters)
        possible_words = [w for w, c in word_counters if self.can_make_word(w, available)] # possible words with the letters that I have
        # remove words that are not of the right length
        self.trie = pygtrie.CharTrie()
        valid_words = []
        for word in possible_words:
            if len(word) in self.word_counts.keys():
                valid_words.append(word)
                self.trie[word] = True
        return valid_words

    def can_make_word(self, word, available):
        temp = {}
        for letter in word:
            if letter not in available:
                return False
            temp[letter] = temp.get(letter, 0) + 1
            if temp[letter] > available[letter]:
                return False
        return True

    def isValidFind(self, curr):
        if curr in self.valid_words_set:
            return True
        else:
            return False
        # for word in self.valid_words:
        #     if word == curr:
        #         return True
        # return False
    
    # def remove_words_of_length(self, length):
    #     self.valid_words = [word for word in self.valid_words if len(word) != length]

    # def update_found_word_dict(self, length):
    #     self.unfound_word_counts[length] -= 1
    #     if self.unfound_word_counts[length] == 0:
    #         del self.unfound_word_counts[length]
    #     self.max_length = max(self.unfound_word_counts.keys())

    def solve(self):
        self.start_all = time.time()
        self.valid_words = self.filter_possible_words()
        self.valid_words_set = set(self.valid_words)
        self.start_dfs = time.time()
        for i in range(self.height):
            for j in range(self.width):
                if self.board[i][j].letter is not None:
                    self.dfs_from(i,j,self.board[i][j].letter)
        self.end_dfs = time.time()
        words_freqs = [(w, zipf_frequency(w, "en")) for w in self.found_words]
        words_freqs_sorted = sorted(words_freqs, key=lambda x: x[1], reverse=True)
        self.end_sort = time.time()
        filtertime = self.start_dfs - self.start_all
        dfstime = self.end_dfs - self.start_dfs
        totaltime = self.end_sort - self.start_all
        sorttime = self.end_sort - self.end_dfs
        with open('found_words.txt', 'w') as f:
            for i, (word, freq) in enumerate(words_freqs_sorted):
                if i == self.num_words:
                    f.write("-------------\n")
                f.write(word+" "+str(freq)+'\n')
            
            f.write("\n\n")
            f.write("Solve times:\n")
            f.write(f"Time DFS: {dfstime:.4f} s\n")
            f.write(f"Time Finishing sorting: {sorttime:.4f} s\n")
            self.end_all = time.time()
            f.write(f"Time Whole Algorithm: {totaltime:.4f} s\n")
        writetime = time.time() - self.end_sort
        file_exists = os.path.isfile("times_record.csv")
        with open("times_record.csv", 'a', newline='') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["Date", "PuzzleHeight", "PuzzleWidth", "Total Time",
                                "Filtering Time", "DFS Time", "Sort Time", "Write Time", "Puzzle"])
            # writer.writerow(["Date", "PuzzleHeight", 'PuzzleWidth', 'Total Time', 'Filtering Time', 'DFS Time', 'Sort Time', 'Write Time', 'Puzzle'])
            writer.writerow([datetime.date.today(), self.height, self.width, totaltime, filtertime, dfstime, sorttime, writetime, self.all_letters])

    def dfs_from(self, i, j, curr):
        directions = [
            (-1, 0), (-1, 1), (0, 1), (1, 1),
            (1, 0), (1, -1), (0, -1), (-1, -1)
        ]
        self.board[i][j].is_inUse = True
        for di, dj in directions:
            m, n = i + di, j + dj
            if not (0 <= m < self.height and 0 <= n < self.width):
                continue

            cell = self.board[m][n]
            if cell is None or cell.is_inUse:
                continue
            
            new = self.board[m][n].get_letter()
            if new is None:
                continue
            new_curr = curr + new
            if self.trie.has_subtrie(new_curr) or new_curr in self.trie:
                if len(new_curr) in self.unfound_word_counts:
                    isGoodWord = self.isValidFind(new_curr)
                    if isGoodWord:
                        self.found_words.add(new_curr)
                if len(new_curr) < self.max_length:
                    self.dfs_from(m, n, new_curr)
        self.board[i][j].is_inUse = False

    
word_counts = {
    4: 96,
    5: 58,
    6: 30,
    7: 17,
    8: 4,
    # 9: 2,
    # 10: 4,
    # 11: 3
}
game = Squaredle(5,5, 205, word_counts)

game.fill_in_board_noninput(['l','e','m','o','n', 'p','u','r','u','p', 'p','i','g','s','e', 'e','a','n','a','h', 's','c','i','m','c'])
game.solve()