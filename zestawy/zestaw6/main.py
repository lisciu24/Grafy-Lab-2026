# Zestaw 6 (Grafy i ich zastosowania)
# 1. Zaimplementować algorytm PageRank dla digrafu metodą polegającą na przechodzeniu od wierzchołka do sąsiedniego
# wierzchołka za pomocą błądzenia przypadkowego.
# 
# 2. Zaimplementować algorytm PageRank dla digrafu metodą iteracji wektora obsadzeń pt.
#
# 3. Zaimplementować algorytm do wyszukiwania możliwie najkrótszej zamkniętej
# drogi przechodzącej przez wszystkie zadane wierzchołki rozrzucone na planszy
# kwadratowej. Zastosować metodę symulowanego wyżarzania opartą o łańcuch
# Markowa, którego pojedyncze kroki są wykonywane jako operacje 2-opt zgodnie
# z algorytmem Metropolisa-Hastingsa.
from argparse import ArgumentParser
from pathlib import Path

from common.directed_graph import draw_digraph
import common.adjacency_list as adjacency_list
from common.generate_random_graph import generate_random_graph
from common.page_rank import page_rank_random, page_rank_vector
from common.conversions import adjacency_list_to_adjacency_matrix
def main():
    parser = ArgumentParser(description="Algorytm PageRank")
    parser.add_argument("--plik", type=Path, default=Path(__file__).with_name("input_graph.txt"),
                        help="Plik z opisem grafu w formie listy sąsiedztwa.")
    parser.add_argument("--losowe", action='store_true', help="Czy podstawowy graf jest losowy?")
    parser.add_argument("--wezly", type=int, default = 10, help="Ilość węzłów w losowym grafie.")
    parser.add_argument("--kroki", type=int, default = 1000000, help="Ilość kroków w page rank błądzeniu przypadkowym.")
    parser.add_argument("--teleportacja", type=float, default = 0.15, help="Szansa na teleportację.")
    parser.add_argument("--tol", type=float, default = 1e-4, help="Wartość progowa page rank z iteracją wektora obsadzeń.")
    args = parser.parse_args()
    graph = None
    if args.losowe:
        graph = adjacency_list.create_list(*generate_random_graph(args.wezly, edges_prob=0.2, digraph=True), digraph=True)
    else:
        graph = adjacency_list.from_file(args.plik)
    rank = page_rank_random(graph=graph, N=args.kroki, d=args.teleportacja)
    dsc = {k: v for k, v in sorted(rank.items(), key=lambda item: item[1], reverse=True)}
    print(dsc)
    rank = page_rank_vector(graph=adjacency_list_to_adjacency_matrix(graph, digraph=True), d=args.teleportacja, tol=args.tol)
    dsc = {k: v for k, v in sorted(rank.items(), key=lambda item: item[1], reverse=True)}
    print(dsc)
    vertices, edges = adjacency_list.get_edges(graph=graph, digraph=True)
    draw_digraph(vertices=vertices, edges=edges)

if __name__ == "__main__":
    main()