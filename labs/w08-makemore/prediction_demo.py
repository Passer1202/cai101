"""Fixed three-character teaching example. Uses only the standard library."""

from math import exp, log


def softmax(logits):
    offset = max(logits)
    weights = [exp(value - offset) for value in logits]
    total = sum(weights)
    return [weight / total for weight in weights]


def main():
    print("current: b; candidates: ('.', 'a', 'b'); target: '.'")
    print("smoothed count distribution: (0.5, 0.25, 0.25)")
    logits = [0.0, 0.0, 0.0]
    target = [1, 0, 0]
    before = softmax(logits)
    gradient = [probability - expected for probability, expected in zip(before, target)]
    rate = 0.6
    updated = [value - rate * derivative for value, derivative in zip(logits, gradient)]
    after = softmax(updated)
    for label, values in (
        ("initial logits", logits),
        ("initial probabilities", before),
        ("gradient", gradient),
        ("updated logits", updated),
        ("updated probabilities", after),
    ):
        print(f"{label}: ({', '.join(f'{value:.4f}' for value in values)})")
    print(f"loss: {-log(before[0]):.4f} -> {-log(after[0]):.4f}")


if __name__ == "__main__":
    main()
