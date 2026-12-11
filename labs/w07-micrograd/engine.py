"""One scalar autodiff engine; implement the core operations below."""


class Value:
    def __init__(self, data, parents=(), op=""):
        self.data = float(data)
        self.grad = 0.0
        self.parents = tuple(parents)
        self.op = op
        self._backward = lambda: None

    @staticmethod
    def wrap(other):
        """Keep an existing Value or wrap an int or float as a constant leaf."""
        return other if isinstance(other, Value) else Value(other)

    def __repr__(self):
        return f"Value(data={self.data:g}, grad={self.grad:g})"

    def __add__(self, other):
        """Add another Value, int, or float and record its gradient contribution."""
        raise NotImplementedError("W07-T1: addition with a local backward callback")

    def __radd__(self, other):
        return self + other

    def __mul__(self, other):
        """Multiply by another Value, int, or float and record its gradient contribution."""
        raise NotImplementedError("W07-T1: multiplication with a local backward callback")

    def __rmul__(self, other):
        return self * other

    def relu(self):
        raise NotImplementedError("W07-T2: ReLU; choose derivative 0 at the origin")

    def backward(self):
        """Clear all reachable gradients, seed self.grad=1, then propagate."""
        raise NotImplementedError("W07-T3: reverse topological traversal and propagation")
