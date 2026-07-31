from itertools import permutations
import heapq

INFINITY = float("inf")


def matrix_reduction(matrix):
    """
    Perform row and column reduction on the cost matrix.
    Returns the reduced matrix and the total reduction cost.
    """

    reduced = [row[:] for row in matrix]
    size = len(reduced)
    reduction_cost = 0

    # Row reduction
    for row in range(size):
        minimum = min(reduced[row])

        if minimum != 0 and minimum != INFINITY:
            reduction_cost += minimum

            for col in range(size):
                if reduced[row][col] != INFINITY:
                    reduced[row][col] -= minimum

    # Column reduction
    for col in range(size):
        minimum = min(reduced[row][col] for row in range(size))

        if minimum != 0 and minimum != INFINITY:
            reduction_cost += minimum

            for row in range(size):
                if reduced[row][col] != INFINITY:
                    reduced[row][col] -= minimum

    return reduced, reduction_cost


def find_best_tour(graph):
    """
    Solve TSP using brute force search.
    Returns the optimal path and its minimum cost.
    """

    total = len(graph)
    remaining = list(range(1, total))

    optimum_cost = INFINITY
    optimum_path = []

    for order in permutations(remaining):

        route = [0] + list(order) + [0]

        travel_cost = 0

        for i in range(total):
            travel_cost += graph[route[i]][route[i + 1]]

        if travel_cost < optimum_cost:
            optimum_cost = travel_cost
            optimum_path = route

    return optimum_path, optimum_cost


# Cost Matrix
distance = [
    [INFINITY, 10, 8, 9, 7],
    [10, INFINITY, 10, 5, 6],
    [8, 10, INFINITY, 8, 9],
    [9, 5, 8, INFINITY, 6],
    [7, 6, 9, 6, INFINITY]
]

city_names = ["A", "B", "C", "D", "E"]

best_route, minimum_distance = find_best_tour(distance)

print("5-City Travelling Salesman Problem\n")

print("Cost Matrix:")
print(f'{"":>4}', end="")

for city in city_names:
    print(f"{city:>6}", end="")
print()

for index, row in enumerate(distance):

    print(f"{city_names[index]:>4}", end="")

    for value in row:
        if value == INFINITY:
            print(f'{"INF":>6}', end="")
        else:
            print(f"{value:>6}", end="")
    print()

print("\nOptimal Tour:")
print(" -> ".join(city_names[i] for i in best_route))

print("\nMinimum Cost:", minimum_distance)

print("\nPath Verification:")

for step in range(len(best_route) - 1):
    start = best_route[step]
    end = best_route[step + 1]

    print(
        f"{city_names[start]} -> {city_names[end]} : "
        f"Cost = {distance[start][end]}"
    )
