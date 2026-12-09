"""CAI101 adaptation of the CS50 Minesweeper exercise interface."""

import random


def neighbors(cell, height, width):
    row, col = cell
    return {(r, c)
            for r in range(max(0, row - 1), min(height, row + 2))
            for c in range(max(0, col - 1), min(width, col + 2))
            if (r, c) != cell}


class Sentence:
    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count

    def known_mines(self):
        """Return a new set of cells that must be mines."""
        raise NotImplementedError("W02-T1: infer mines from a complete count")

    def known_safes(self):
        """Return a new set of cells that must be safe."""
        raise NotImplementedError("W02-T1: infer safe cells from zero count")

    def mark_mine(self, cell):
        """If present, remove this cell and decrement the remaining count."""
        raise NotImplementedError("W02-T2: propagate a mine into this sentence")

    def mark_safe(self, cell):
        """If present, remove this cell without changing count."""
        raise NotImplementedError("W02-T2: propagate a safe cell into this sentence")


class MinesweeperAI:
    def __init__(self, height=8, width=8, seed=None):
        self.height, self.width = height, width
        self.cells = {(r, c) for r in range(height) for c in range(width)}
        self.moves_made = set()
        self.mines = set()
        self.safes = set()
        self.knowledge = []
        self.rng = random.Random(seed)

    def mark_mine(self, cell):
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        self.safes.add(cell)
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        self.moves_made.add(cell)
        self.mark_safe(cell)
        adjacent = neighbors(cell, self.height, self.width)
        unknown, remaining = self.remaining_sentence(adjacent, count)
        if unknown:
            self.knowledge.append(Sentence(unknown, remaining))
        self.infer_direct()

    def remaining_sentence(self, adjacent, count):
        """Return (unknown neighbors, remaining mine count)."""
        raise NotImplementedError("W02-T3: exclude known neighbors and adjust the count")

    def infer_direct(self):
        """Provided: apply only the two direct rules until reaching a fixed point."""
        while True:
            safes, mines = set(), set()
            for sentence in self.knowledge:
                safes.update(sentence.known_safes())
                mines.update(sentence.known_mines())
            safes.difference_update(self.safes)
            mines.difference_update(self.mines)
            self.knowledge = [sentence for sentence in self.knowledge if sentence.cells]
            if not safes and not mines:
                return
            for cell in safes:
                self.mark_safe(cell)
            for cell in mines:
                self.mark_mine(cell)

    def make_safe_move(self):
        """Return an unvisited known safe cell, or None."""
        raise NotImplementedError("W02-T4: choose a known safe move")

    def make_random_move(self):
        """Sample uniformly from unvisited cells that are not known mines."""
        raise NotImplementedError("W02-T4: choose a legal fallback or None")
