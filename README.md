# Squaredle Solver

## Running the Program

### Step 1: Configure the Puzzle

Open `squaredly.py` and scroll to the bottom of the file. Before running the program, you will need to update a few variables.

First, update the `word_counts` dictionary. The exact values are not currently important, but **you must include an entry for the longest word in the puzzle**, since the solver uses this to determine the maximum search depth.

For example, if today's puzzle contains:

* 35 four-letter words
* 20 five-letter words
* 7 six-letter words
* 2 nine-letter words
* 1 ten-letter word

then your dictionary should look something like this:

```python
word_counts = {
    4: 35,
    5: 20,
    6: 7,
    9: 2,
    10: 1
}
```

At the moment, the values themselves are largely arbitrary. In a future version of the program, the solver may distinguish between required puzzle words and bonus words, at which point these counts will become meaningful.

### Step 2: Create the Solver

Instantiate a `SquaredleSolver` object by providing the following information:

* Puzzle height
* Puzzle width
* Total number of words in the puzzle (currently arbitrary for the same reason described above)
* The `word_counts` dictionary

### Step 3: Enter the Puzzle

Enter the puzzle letters in **row-major order**, meaning left to right across each row, then top to bottom.

For example, the puzzle:

```
A B C
D E F
G H I
```

would be entered as:

```
A B C D E F G H I
```

### Step 4: Run the Program

Save your changes and run `squaredly.py`.

---

# Output

All discovered words are written to:

```
found_words.txt
```

The file is overwritten each time the program is run.

---

# Performance Records

Each solve is recorded in:

```
times_record.csv
```

This file stores puzzle information and solve times for performance tracking.

---

# Algorithm Overview

The solver uses several optimizations to reduce the search space before exploring the puzzle.

### 1. Letter Frequency Filtering

The program first counts the occurrence of every letter in the puzzle (for example, 5 A's, 2 T's, and 1 C). It then filters the dictionary, removing any words that require letters unavailable in the puzzle.

### 2. Trie Construction

The remaining candidate words are inserted into a trie (prefix tree), allowing extremely efficient prefix lookups during the search.

### 3. Puzzle Search

The solver performs a depth-first search starting from every cell in the puzzle. As it traverses neighboring letters, it:

* Marks cells as visited so they cannot be reused.
* Builds the current word one letter at a time.
* Checks whether the current prefix exists in the trie.

If no word begins with the current prefix, the search immediately backtracks. For example:

* The prefix `"abo"` continues because words such as `"about"` exist.
* The prefix `"xjw"` is impossible, so that branch is pruned immediately.

Whenever the current sequence forms a complete word in the trie, it is added to the solution set.

### 4. Word Ranking

After all words have been found, each discovered word is scored using a word-frequency package. This was originally an attempt to distinguish required puzzle words from bonus words. While the approach was not accurate enough for reliable classification, the frequency scores are still used to sort the output.

### 5. Results

Finally, the discovered words are written to `found_words.txt`, sorted by estimated word frequency.

---

# Notes

The current implementation has been optimized significantly for solving speed compared to earlier versions. While there is still room for improvement, most major bottlenecks have been addressed.

Some legacy code from previous implementations still remains (for example, data structures that became unnecessary after switching to a trie). These have little impact on performance and may be removed in future cleanup efforts.
