from math import dist, exp
from random import randrange, random, sample


def cycle_length(points: list[tuple[float, float]], cycle: list[int]) -> float:
    length = 0.0
    for i, vertex in enumerate(cycle):
        previous = cycle[i - 1]
        length += dist(points[previous], points[vertex])
    return length


def simulated_annealing(points: list[tuple[float, float]], max_it: int = 1000,
                        runs: int = 3) -> tuple[list[int], float]:
    size = len(points)
    best_cycle = list(range(size))
    best_length = cycle_length(points, best_cycle)
    if size < 4:
        return best_cycle, best_length

    for _ in range(runs):
        cycle = sample(range(size), size)
        length = cycle_length(points, cycle)
        if length < best_length:
            best_cycle = cycle.copy()
            best_length = length

        for i in range(100, 1, -1):
            temperature = 0.001 * i ** 2
            for _ in range(max_it):
                left = randrange(size)
                right = (left + randrange(2, size - 1)) % size
                if left > right:
                    left, right = right, left

                a = points[cycle[left]]
                b = points[cycle[left + 1]]
                c = points[cycle[right]]
                d = points[cycle[(right + 1) % size]]
                delta = dist(a, c) + dist(b, d) - dist(a, b) - dist(c, d)

                if delta < 0 or random() < exp(-delta / temperature):
                    cycle[left + 1 : right + 1] = reversed(cycle[left + 1 : right + 1])
                    length += delta
                    if length < best_length:
                        best_cycle = cycle.copy()
                        best_length = length

    return best_cycle, cycle_length(points, best_cycle)
