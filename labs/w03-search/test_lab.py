import unittest

try:
    from search import SearchProblem, breadthFirstSearch, depthFirstSearch
except ModuleNotFoundError as error:
    if error.name != "search":
        raise
    raise ImportError("W03: run 'python run_search.py test' from the lab directory.") from error


class Maze(SearchProblem):
    edges = {"S": [("A","E",1),("B","N",1)], "A":[("S","W",1),("C","E",1)],
             "B":[("G","E",1)], "C":[("G","N",1)], "G":[]}

    def __init__(self, start="S", goal="G"):
        self.start = start
        self.goal = goal

    def getStartState(self):
        return self.start

    def isGoalState(self, state):
        return state == self.goal

    def getSuccessors(self, state):
        return self.edges[state]

    def follow(self, actions):
        state, _ = self.trace(actions)
        return state

    def getCostOfActions(self, actions):
        _, cost = self.trace(actions)
        return cost

    def trace(self, actions):
        state = self.start
        total_cost = 0
        for action in actions:
            state, cost = next((target, cost) for target, step, cost in self.edges[state]
                               if step == action)
            total_cost += cost
        return state, total_cost


class W03(unittest.TestCase):
    def test_t1_depth(self):
        maze = Maze()
        self.assertEqual(maze.follow(depthFirstSearch(maze)), "G")
        self.assertEqual(depthFirstSearch(Maze("G")), [])
        self.assertEqual(depthFirstSearch(Maze(goal="missing")), [])

    def test_t2_breadth(self):
        self.assertEqual(breadthFirstSearch(Maze()), ["N", "E"])
        self.assertEqual(breadthFirstSearch(Maze("G")), [])
        self.assertEqual(breadthFirstSearch(Maze(goal="missing")), [])


if __name__ == "__main__":
    unittest.main()
