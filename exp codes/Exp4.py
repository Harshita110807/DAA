import heapq

# ---------------- Dijkstra Algorithm ----------------
def shortest_path(graph, start):
    vertices = len(graph)

    distance = [float("inf")] * vertices
    parent = [-1] * vertices
    visited = [False] * vertices

    distance[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_dist, vertex = heapq.heappop(priority_queue)

        if visited[vertex]:
            continue

        visited[vertex] = True

        for neighbour, cost in graph[vertex]:
            new_distance = current_dist + cost

            if new_distance < distance[neighbour]:
                distance[neighbour] = new_distance
                parent[neighbour] = vertex
                heapq.heappush(priority_queue, (new_distance, neighbour))

    return distance, parent


# ---------------- Path Finder ----------------
def get_path(parent, start, end):
    route = []

    while end != -1:
        route.append(end)
        end = parent[end]

    route.reverse()

    if route and route[0] == start:
        return route
    return []


# ---------------- Graph ----------------
graph = [
    [(1, 4), (2, 1)],      # Vertex 0
    [(3, 1)],              # Vertex 1
    [(1, 2), (3, 5)],      # Vertex 2
    [(4, 3)],              # Vertex 3
    [(5, 2)],              # Vertex 4
    []                     # Vertex 5
]

source = 0

distance, parent = shortest_path(graph, source)

print(f"Shortest paths from vertex {source}:")
print(f'{"Vertex":>8} {"Distance":>10} {"Path":>30}')
print("-" * 55)

for vertex in range(len(graph)):
    route = get_path(parent, source, vertex)

    if route:
        path = " -> ".join(str(x) for x in route)
    else:
        path = "No path"

    if distance[vertex] == float("inf"):
        value = "INF"
    else:
        value = distance[vertex]

    print(f"{vertex:>8} {str(value):>10} {path:>30}")