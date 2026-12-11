"""Optional Q3 and Q4 exercises for the CS188 Fall 2024 SearchProblem interface."""


def nullHeuristic(state, problem=None):
    """Default estimate for A*: assume zero remaining cost."""
    return 0


def uniformCostSearch(problem):
    """Return a minimum-cost action list for nonnegative steps, or [] if unreachable."""
    raise NotImplementedError("W03-Q3: uniform-cost search with a priority queue")


def aStarSearch(problem, heuristic=nullHeuristic):
    """Return a minimum-cost action list for an admissible heuristic.

    Call heuristic(state, problem). Reopen an expanded state if a cheaper path
    reaches it. Return [] if no path exists.
    """
    raise NotImplementedError("W03-Q4: A* search with path cost and heuristic")
