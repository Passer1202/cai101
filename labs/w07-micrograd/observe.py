"""Small graph and finite-difference helpers supplied by CAI101."""


def central_difference(function, x, step=1e-5):
    return (function(x + step) - function(x - step)) / (2 * step)


def draw(root):
    import matplotlib.pyplot as plt

    levels = {root: 0}
    pending = [root]
    while pending:
        child = pending.pop()
        for parent in child.parents:
            depth = levels[child] + 1
            if depth > levels.get(parent, -1):
                levels[parent] = depth
                pending.append(parent)
    columns = {}
    positions = {}
    for node, depth in levels.items():
        row = columns.get(depth, 0)
        positions[node] = (-depth * 2, -row)
        columns[depth] = row + 1

    fig, ax = plt.subplots(figsize=(max(5, 2 * len(columns)), max(2, max(columns.values()) + 1)))
    for node, (x, y) in positions.items():
        for parent in dict.fromkeys(node.parents):
            ax.annotate("", (x, y), positions[parent],
                        arrowprops=dict(arrowstyle="->", shrinkA=32, shrinkB=32, color="#457366"))
        ax.text(x, y, f"{node.op or 'leaf'}\n{node.data:g} | {node.grad:g}", ha="center", va="center",
                bbox=dict(boxstyle="round", facecolor="#edf5ef", edgecolor="#457366"))
    ax.set_xlim(-2 * len(columns) + 0.5, 1.5)
    ax.set_ylim(-max(columns.values()) + 0.25, 0.75)
    ax.axis("off")
    return fig
