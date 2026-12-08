from argparse import ArgumentParser
from pathlib import Path
from random import seed

import matplotlib.pyplot as plt
import networkx as nx

from common.flow_network import ford_fulkerson, generate_flow_network
from common.util import print_matrix


def read_network(filename: Path) -> tuple[list[int], list[list[int]]]:
    with filename.open(encoding="utf-8") as file:
        sizes = list(map(int, file.readline().split()))
        capacity = [list(map(int, line.split())) for line in file if line.strip()]

    size = sum(sizes)
    if len(sizes) < 2 or sizes[0] != 1 or sizes[-1] != 1 or min(sizes) < 1:
        raise ValueError("Pierwszy wiersz musi zawierać rozmiary warstw od źródła do ujścia.")
    if len(capacity) != size or any(len(row) != size for row in capacity):
        raise ValueError(f"Oczekiwano macierzy przepustowości {size} x {size}.")
    if any(value < 0 for row in capacity for value in row):
        raise ValueError("Przepustowości muszą być nieujemne.")
    if any(row[0] or row[u] for u, row in enumerate(capacity)) or any(capacity[-1]):
        raise ValueError("Sieć nie może zawierać pętli, łuków do źródła ani łuków z ujścia.")
    return sizes, capacity


def save_network(filename: Path, sizes: list[int], capacity: list[list[int]]) -> None:
    with filename.open("w", encoding="utf-8") as file:
        for row in [sizes, *capacity]:
            print(*row, file=file)


def draw_network(sizes: list[int], capacity: list[list[int]], flow: list[list[int]],
                 output: Path | None) -> None:
    pos = {}
    vertex = 0
    for layer, size in enumerate(sizes):
        for row in range(size):
            pos[vertex] = (layer, (size - 1) / 2 - row)
            vertex += 1

    graph = nx.DiGraph()
    graph.add_nodes_from(pos)
    labels = {}
    for u, row in enumerate(capacity):
        for v, value in enumerate(row):
            if value:
                graph.add_edge(u, v)
                labels[u, v] = f"{flow[u][v]}/{value}"

    vertex_labels = {u: str(u) for u in pos}
    vertex_labels[0] = "s"
    vertex_labels[vertex - 1] = "t"
    connection = "arc3,rad=0.16"
    plt.figure(figsize=(2 * len(sizes), 6))
    nx.draw_networkx(graph, pos, labels=vertex_labels, connectionstyle=connection,
                     node_color="lightblue", arrows=True, arrowsize=17)
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels, connectionstyle=connection,
                                 rotate=False, font_size=9)
    plt.title("Sieć przepływowa (przepływ / przepustowość)")
    plt.axis("off")
    plt.tight_layout()
    if output:
        plt.savefig(output)
    else:
        plt.show()


def main():
    parser = ArgumentParser(description="Wygeneruj sieć przepływową i znajdź maksymalny przepływ.")
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument("-n", "--warstwy", type=int, default=3,
                        help="liczba warstw pośrednich, domyślnie 3")
    inputs.add_argument("--plik", type=Path, help="wczytaj rozmiary warstw i macierz przepustowości")
    parser.add_argument("--zapisz", type=Path, help="zapisz sieć do pliku tekstowego")
    parser.add_argument("--rysunek", type=Path, help="zapisz rysunek, np. siec.png")
    parser.add_argument("--ziarno", type=int, help="ziarno generatora losowego")
    args = parser.parse_args()
    seed(args.ziarno)

    try:
        if args.plik:
            sizes, capacity = read_network(args.plik)
        else:
            if args.warstwy < 2:
                parser.error("liczba warstw pośrednich musi wynosić co najmniej 2")
            sizes, capacity = generate_flow_network(args.warstwy)
        if args.zapisz:
            save_network(args.zapisz, sizes, capacity)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    max_flow, flow = ford_fulkerson(capacity, 0, len(capacity) - 1)
    print("Rozmiary warstw:", *sizes)
    print("Macierz przepustowości:")
    print_matrix(capacity)
    print("Macierz przepływu:")
    print_matrix(flow)
    print(f"Maksymalny przepływ: {max_flow}")
    draw_network(sizes, capacity, flow, args.rysunek)


if __name__ == "__main__":
    main()
