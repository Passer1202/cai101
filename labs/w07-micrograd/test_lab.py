import unittest
from engine import Value
from observe import central_difference


class W07(unittest.TestCase):
    def test_t1_local(self):
        x = Value(3)
        result = x + x
        self.assertEqual(result.data, 6)
        result.grad = 1
        result._backward()
        self.assertEqual(x.grad, 2)
        x.grad = 0
        squared = x * x
        self.assertEqual(squared.data, 9)
        squared.grad = 1
        squared._backward()
        self.assertEqual(x.grad, 6)

    def test_t1_mixed_operands(self):
        cases = [
            ("Value + int", lambda x: x + 2, 6, 2),
            ("float + Value", lambda x: 0.5 + x, 4.5, 2),
            ("Value * float", lambda x: x * 0.5, 2, 1),
            ("int * Value", lambda x: -3 * x, -12, -6),
        ]
        for label, operation, expected_value, expected_grad in cases:
            with self.subTest(operation=label):
                x = Value(4)
                output = operation(x)
                self.assertIsInstance(output, Value)
                self.assertEqual(output.data, expected_value)
                output.grad = 2
                output._backward()
                self.assertEqual(x.grad, expected_grad)

    def test_t2_relu(self):
        for value, derivative in [(-2,0),(0,0),(2,1)]:
            x = Value(value)
            y = x.relu()
            self.assertEqual(y.data, max(0, value))
            y.grad = 1
            y._backward()
            self.assertEqual(x.grad, derivative)

    def test_t3_shared(self):
        x = Value(2)
        shared = x * x
        output = (shared + shared + x).relu()
        output.backward()
        expected = central_difference(lambda value: max(0, 2 * value**2 + value), 2)
        self.assertAlmostEqual(x.grad, expected, delta=1e-5)
        output.backward()
        self.assertAlmostEqual(x.grad, expected, delta=1e-5)
        self.assertEqual(output.grad, 1)
        self.assertEqual(shared.grad, 2)

    def test_t3_mixed_gradient(self):
        x = Value(2)
        output = 5 + x * -2.5 + 3 * (x + 1)
        self.assertEqual(output.data, 9)
        output.backward()
        self.assertEqual(output.grad, 1)
        self.assertAlmostEqual(x.grad, 0.5)


if __name__ == "__main__":
    unittest.main()
