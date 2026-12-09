"""Course exercises using the CS50 Tic-Tac-Toe interface."""

X = "X"
O = "O"
EMPTY = None


def initial_state():
    return [[EMPTY, EMPTY, EMPTY] for _ in range(3)]


def player(board):
    """Return X or O, the next player on a nonterminal legal board."""
    raise NotImplementedError("W01-T1: count marks and determine whose turn it is")


def actions(board):
    """Return the set of (row, column) empty cells, or an empty set at terminal."""
    raise NotImplementedError("W01-T2: enumerate legal actions")


def result(board, action):
    """Return a new board without modifying board; raise ValueError if illegal."""
    raise NotImplementedError("W01-T2: apply a move to a copy")


def winner(board):
    """Return X, O, or None after checking rows, columns and diagonals."""
    raise NotImplementedError("W01-T1: detect three matching nonempty marks")


def terminal(board):
    """Return whether someone has won or no cells remain empty."""
    raise NotImplementedError("W01-T1: detect game over")


def utility(board):
    """Score terminal positions from X's perspective: 1, -1, or 0."""
    raise NotImplementedError("W01-T1: score the outcome")


def minimax(board):
    """Return one optimal legal action, or None on a terminal board."""
    raise NotImplementedError("W01-T3: search alternating maximum and minimum layers")
