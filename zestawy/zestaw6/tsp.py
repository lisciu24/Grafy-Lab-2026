from argparse import ArgumentParser
from math import isfinite
from pathlib import Path
from random import seed

import matplotlib.pyplot as plt

from common.simulated_annealing import simulated_annealing


def read_points(filename: Path) -> list[tuple[float, float]]:
    points = []
    with filename.open(encoding="utf-8") as file:
        for line in file:
            if line.strip():
                x, y = map(float, line.split())
                points.append((x, y))
    if not points or any(not isfinite(value) for point in points for value in point):
        raise ValueError("Podaj co najmniej jeden punkt z dwoma skończonymi współrzędnymi.")
    return points


def draw_cycle(points: list[tuple[float, float]], cycle: list[int], output: Path | None) -> None:
    xs, ys = zip(*(points[v] for v in cycle))
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(xs, ys, "o-")
    for v, point in enumerate(points):
        ax.annotate(str(v), point, xytext=(4, 4), textcoords="offset points")
    ax.set_aspect("equal")
    ax.set_box_aspect(1)
    ax.set_title("Trasa komiwojażera")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    fig.tight_layout()
    if output:
        fig.savefig(output)
    else:
        plt.show()


def main():
    parser = ArgumentParser(description="Znajdź krótką trasę komiwojażera metodą 2-opt i wyżarzania.")
    parser.add_argument("--plik", type=Path, default=Path(__file__).with_name("input_points.txt"),
                        help="plik ze współrzędnymi x y, jedna para w wierszu")
    parser.add_argument("--iteracje", type=int, default=1000,
                        help="liczba kroków dla każdej temperatury, domyślnie 1000")
    parser.add_argument("--powtorzenia", type=int, default=3,
                        help="liczba uruchomień z losowych cykli, domyślnie 3")
    parser.add_argument("--rysunek", type=Path, help="zapisz rysunek, np. trasa.png")
    parser.add_argument("--ziarno", type=int, help="ziarno generatora losowego")
    args = parser.parse_args()
    if args.iteracje < 1 or args.powtorzenia < 1:
        parser.error("liczba iteracji i powtórzeń musi być dodatnia")

    try:
        points = read_points(args.plik)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    seed(args.ziarno)
    cycle, length = simulated_annealing(points, args.iteracje, args.powtorzenia)
    cycle.append(cycle[0])
    print("Trasa:", " -> ".join(map(str, cycle)))
    print(f"Długość: {length:.4f}")
    draw_cycle(points, cycle, args.rysunek)


if __name__ == "__main__":
    main()
