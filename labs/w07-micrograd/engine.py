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
        return other if isinstance(other, Value) else Value(other)

    def __repr__(self):
        return f"Value(data={self.data:g}, grad={self.grad:g})"

    def __add__(self, other):
        raise NotImplementedError("W07-T1: addition with a local backward callback")

    def __radd__(self, other):
        return self + other

    def __mul__(self, other):
        raise NotImplementedError("W07-T1: multiplication with a local backward callback")

    def __rmul__(self, other):
        return self * other

    def relu(self):
        raise NotImplementedError("W07-T2: ReLU; choose derivative 0 at the origin")

    def backward(self):
        """Clear all reachable gradients, seed self.grad=1, then propagate."""
        raise NotImplementedError("W07-T3: reverse topological traversal and propagation")
