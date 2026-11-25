def create_matrix(vertices: int, edges: list[tuple[int, int]], *, 
                  digraph: bool = False)->list[list[int]]:
    if vertices < 0:
        raise ValueError("Number of vertices cannot be a negative number.")
    if (not digraph and len(edges) > vertices * (vertices - 1) / 2) or (digraph and len(edges) > vertices * (vertices - 1)):
        raise ValueError("Number of edges out of possible range.")
    for edge in edges:
        if edge[0] > vertices - 1:
            raise ValueError(f"Edge ({edge[0]}, {edge[1]}) is incorrect. Vertex with label {edge[0]} does not exist.")
        if edge[1] > vertices - 1:
            raise ValueError(f"Edge ({edge[0]}, {edge[1]}) is incorrect. Vertex with label {edge[1]} does not exist.")
    matrix = [[0] * vertices for _ in range(vertices)]
    
    for edge in edges:
        u, v = edge
        matrix[u][v] = 1
        if not digraph:
            matrix[v][u] = 1
    
    return matrix

def add_vertex(neighbours: list[int], graph: list[list[int]], *, 
               digraph: bool = False) -> list[list[int]]:
    new_vertex = len(graph)
    
    new_row = []

    for i in range(new_vertex):
        if i in neighbours:
            graph[i].append(1 if not digraph else 0)
            new_row.append(1)
        else:
            graph[i].append(0)
            new_row.append(0)

    new_row.append(0)

    graph.append(new_row)

    return graph

def drop_vertex(vertex_number: int, graph: list[list[int]]) -> list[list[int]]:
    graph.pop(vertex_number)
    
    for row in graph:
        row.pop(vertex_number)
        
    return graph

def get_edges(graph: list[list[int]], *, 
              digraph: bool = False) -> tuple[int, list[tuple[int, int]]]:
    size = len(graph)
    edges = []
    for row in range(size):
        for col in range(row if not digraph else 0, size):
            if graph[row][col] == 1:
                edges.append((row, col))
    return (size, edges)

def from_file(filename: str) -> list[list[int]]: 
    with open(filename, 'r') as f:
        m = [[int(num) for num in line.split()] for line in f]
    return m