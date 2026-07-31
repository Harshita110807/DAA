def valid_position(state, current_row, current_col):
    """Check whether a queen can be placed safely."""

    for r in range(current_row):
        c = state[r]

        # Same column
        if c == current_col:
            return False

        # Same diagonal
        if abs(current_row - r) == abs(current_col - c):
            return False

    return True


def n_queen_solver(size):
    """Find all possible solutions using backtracking."""

    queen_pos = [-1] * size
    answer_list = []
    steps = [0]

    def search(row):

        if row == size:
            answer_list.append(queen_pos[:])
            return

        for column in range(size):

            if valid_position(queen_pos, row, column):
                queen_pos[row] = column

                search(row + 1)

                # Remove queen (backtrack)
                queen_pos[row] = -1

                steps[0] += 1

    search(0)

    return answer_list, steps[0]


def show_board(arrangement, size):
    """Display a chessboard."""

    border = " +" + "---+" * size
    print(border)

    for r in range(size):
        print(" |", end="")

        for c in range(size):
            symbol = "Q" if arrangement[r] == c else "."
            print(f" {symbol} |", end="")

        print()
        print(border)


# Driver Code
sizes = [4, 6, 8]

for board_size in sizes:

    solutions, backtrack_steps = n_queen_solver(board_size)

    print(f"N = {board_size}: {len(solutions)} solutions, {backtrack_steps} backtracks")

    if board_size == 4:

        print(f"\nAll solutions for {board_size}-Queens:")

        for number, solution in enumerate(solutions, start=1):
            print(f"\nSolution {number}: {solution}")
            show_board(solution, board_size)
