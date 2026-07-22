class Cell:
    def __init__(self):
        self.letter = None
        self.num_starts = None
        self.num_contains = None
        self.is_inUse = False

    def __repr__(self):
        return f"Cell({self.letter})"
    
    def get_letter(self):
        return self.letter
    
    def set_letter(self, letter):
        if letter is None:
            self.letter = None
        elif letter.isalpha() and len(letter) == 1:
            self.letter = letter
        else:
            raise ValueError(f"{letter} is not a valid value for a squaredle cell")
        