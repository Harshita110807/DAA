import heapq


# -------------------- Disjoint Set --------------------
class DisjointSet:
    def __init__(self, vertices):
        self.parent = [i for i in range(vertices)]
        self.height = [0] * vertices

    def find_parent(self, node):
        while self.parent[node] != node:
            self.parent[node] = self.parent[self.parent[node]]
            node = self.parent[node]
        return node

    def merge(self, a, b):
        rootA = self.find_parent(a)
        rootB = self.find_parent(b)

        if rootA == rootB:
            return False

        if self.height[rootA] < self.height[rootB]:
            self.parent[rootA] = rootB
        elif self.height[rootA] > self.height[rootB]:
            self.parent[rootB] = rootA
        else:
            self.parent[rootB] = rootA
            self.height[rootA] += 1

        return True


# -------------------- Kruskal Algorithm --------------------
def kruskal_algorithm(vertices, edge_list):
    edge_list = sorted(edge_list, key=lambda x: x[0])

    ds = DisjointSet(vertices)

    mst_edges = []
    total_cost = 0

    for weight, u, v in edge_list:
        if ds.merge(u, v):
            mst_edges.append((u, v, weight))
            total_cost += weight

        if len(mst_edges) == vertices - 1:
            break

    return mst_edges, total_cost


# -------------------- Prim Algorithm --------------------
def prim_algorithm(vertices, graph, source=0):

    visited = [False] * vertices
    minimum = [float("inf")] * vertices
    previous = [-1] * vertices

    minimum[source] = 0

    priority_queue = [(0, source)]

    mst_edges = []
    total_cost = 0

    while priority_queue:

        current_weight, current_node = heapq.heappop(priority_queue)

        if visited[current_node]:
            continue

        visited[current_node] = True

        if previous[current_node] != -1:
            mst_edges.append(
                (previous[current_node], current_node, current_weight)
            )
            total_cost += current_weight

        neighbours = graph.get(current_node, [])

        for next_node, edge_weight in neighbours:

            if not visited[next_node] and edge_weight < minimum[next_node]:

                minimum[next_node] = edge_weight
                previous[next_node] = current_node

                heapq.heappush(priority_queue, (edge_weight, next_node))

    return mst_edges, total_cost


# -------------------- Graph Data --------------------
vertices = 7

graph_edges = [
    (7, 0, 1),
    (5, 0, 3),
    (8, 1, 2),
    (9, 1, 3),
    (7, 1, 4),
    (5, 2, 4),
    (15, 3, 4),
    (6, 3, 5),
    (8, 4, 5),
    (9, 4, 6),
    (11, 5, 6)
]

graph = {}

for weight, start, end in graph_edges:

    if start not in graph:
        graph[start] = []

    if end not in graph:
        graph[end] = []

    graph[start].append((end, weight))
    graph[end].append((start, weight))


# -------------------- Execute Algorithms --------------------
kruskal_result, kruskal_cost = kruskal_algorithm(vertices, graph_edges.copy())

prim_result, prim_cost = prim_algorithm(vertices, graph)


# -------------------- Display Result --------------------
print("=== Kruskal's MST ===")

for u, v, w in kruskal_result:
    print(f"  Edge ({u} - {v})  Weight: {w}")

print(f"  Total MST Cost: {kruskal_cost}")

print()

print("=== Prim's MST ===")

for u, v, w in prim_result:
    print(f"  Edge ({u} - {v})  Weight: {w}")

print(f"  Total MST Cost: {prim_cost}")