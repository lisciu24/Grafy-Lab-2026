from collections import deque
from random import choice, randint, sample


def generate_flow_network(n: int) -> tuple[list[int], list[list[int]]]:
    sizes = [1] + [randint(2, n) for _ in range(n)] + [1]
    layers = []
    size = 0
    for count in sizes:
        layers.append(range(size, size + count))
        size += count

    edges = set()
    for left, right in zip(layers, layers[1:]):
        for u in left:
            edges.add((u, choice(right)))
        for v in right:
            edges.add((choice(left), v))

    candidates = [
        (u, v) for u in range(size - 1) for v in range(1, size)
        if u != v and (u, v) not in edges
    ]
    edges.update(sample(candidates, 2 * n))

    capacity = [[0] * size for _ in range(size)]
    for u, v in sorted(edges):
        capacity[u][v] = randint(1, 10)
    return sizes, capacity


def bfs(residual: list[list[int]], source: int, sink: int) -> list[int]:
    parents = [-1] * len(residual)
    parents[source] = source
    queue = deque([source])

    while queue:
        u = queue.popleft()
        for v, free in enumerate(residual[u]):
            if free > 0 and parents[v] == -1:
                parents[v] = u
                if v == sink:
                    return parents
                queue.append(v)
    return parents


def ford_fulkerson(capacity: list[list[int]], source: int, sink: int) -> tuple[int, list[list[int]]]:
    size = len(capacity)
    flow = [[0] * size for _ in range(size)]
    residual = [row.copy() for row in capacity]
    max_flow = 0

    while True:
        parents = bfs(residual, source, sink)
        if parents[sink] == -1:
            break

        path = []
        v = sink
        while v != source:
            u = parents[v]
            path.append((u, v))
            v = u

        amount = min(residual[u][v] for u, v in path)
        for u, v in path:
            canceled = min(amount, flow[v][u])
            flow[v][u] -= canceled
            flow[u][v] += amount - canceled
            residual[u][v] -= amount
            residual[v][u] += amount
        max_flow += amount

    return max_flow, flow
