import unittest
from search_tasks import breadthFirstSearch, depthFirstSearch


class Maze:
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
        state = self.start
        for action in actions:
            state = next(target for target, step, _ in self.edges[state] if step == action)
        return state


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
