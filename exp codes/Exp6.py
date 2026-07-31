def matrix_chain(dimension_list):
    """
    Matrix Chain Multiplication using Dynamic Programming
    Returns:
        cost_table  -> Minimum multiplication cost
        split_table -> Position to split the chain
    """

    matrices = len(dimension_list) - 1

    cost_table = [[0 for _ in range(matrices + 1)] for _ in range(matrices + 1)]
    split_table = [[0 for _ in range(matrices + 1)] for _ in range(matrices + 1)]

    for length in range(2, matrices + 1):

        for start in range(1, matrices - length + 2):

            end = start + length - 1
            best_cost = float("inf")

            for split in range(start, end):

                current_cost = (
                    cost_table[start][split]
                    + cost_table[split + 1][end]
                    + dimension_list[start - 1]
                    * dimension_list[split]
                    * dimension_list[end]
                )

                if current_cost < best_cost:
                    best_cost = current_cost
                    split_table[start][end] = split

            cost_table[start][end] = best_cost

    return cost_table, split_table


def optimal_order(split_table, left, right):

    if left == right:
        return f"A{left}"

    divide = split_table[left][right]

    first = optimal_order(split_table, left, divide)
    second = optimal_order(split_table, divide + 1, right)

    return "(" + first + " x " + second + ")"


def display_cost_table(cost_table, total):

    print("\nCost Matrix:")

    print("      ", end="")
    for col in range(1, total + 1):
        print(f"A{col:>8}", end="")
    print()

    for row in range(1, total + 1):

        print(f"A{row:<4}", end=" ")

        for col in range(1, total + 1):

            if col < row:
                print(f'{"---":>9}', end="")
            else:
                print(f"{cost_table[row][col]:>9}", end="")

        print()


# Example
dimensions = [10, 30, 5, 60, 10]
num_matrices = len(dimensions) - 1

print("Matrix Dimensions:")
for index in range(num_matrices):
    print(f"A{index + 1}: {dimensions[index]} x {dimensions[index + 1]}")

cost, split = matrix_chain(dimensions)

print("\nMinimum scalar multiplications:", cost[1][num_matrices])
print("Optimal parenthesization:", optimal_order(split, 1, num_matrices))

display_cost_table(cost, num_matrices)
