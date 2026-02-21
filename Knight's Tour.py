# Knight's Tour
# Lamae Maharaj
#
# Two ways to solve it:
#   - Warnsdorff's heuristic (fast)
#   - Backtracking (slow but guaranteed)

BOARD_SIZE = 8

# The 8 L-shaped moves a knight can make
KNIGHT_MOVES = [
    (-2, -1), (-2,  1),
    (-1, -2), (-1,  2),
    ( 1, -2), ( 1,  2),
    ( 2, -1), ( 2,  1)
]


def on_board(row, col):
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def not_visited(row, col, board):
    return board[row][col] == 0


def next_squares(row, col, board):
    moves = []
    for dr, dc in KNIGHT_MOVES:
        r, c = row + dr, col + dc
        if on_board(r, c) and not_visited(r, c, board):
            moves.append((r, c))
    return moves


def onward_moves(row, col, board):
    # used by warnsdorff - how many moves can we make FROM this square
    return len(next_squares(row, col, board))


# ── Warnsdorff ──────────────────────────────────────────────────

def solve_warnsdorff(start_row, start_col):
    board = [[0] * BOARD_SIZE for _ in range(BOARD_SIZE)]
    row, col = start_row, start_col
    board[row][col] = 1

    for step in range(2, BOARD_SIZE ** 2 + 1):
        options = next_squares(row, col, board)

        if not options:
            return None

        # pick whichever square has the least exits (warnsdorff's rule)
        row, col = min(options, key=lambda sq: onward_moves(sq[0], sq[1], board))
        board[row][col] = step

    return board


# ── Backtracking ─────────────────────────────────────────────────

def solve_backtrack(row, col, step, board):
    if step > BOARD_SIZE ** 2:
        return True

    for dr, dc in KNIGHT_MOVES:
        next_r, next_c = row + dr, col + dc
        if on_board(next_r, next_c) and not_visited(next_r, next_c, board):
            board[next_r][next_c] = step
            if solve_backtrack(next_r, next_c, step + 1, board):
                return True
            board[next_r][next_c] = 0   # dead end, undo and try next

    return False


# ── Display ───────────────────────────────────────────────────────

def show_board(board, size=BOARD_SIZE):
    col_labels = "   " + "  ".join(str(c) for c in range(size))
    divider    = "  +" + "---" * size + "+"

    print(col_labels)
    print(divider)
    for row in range(size - 1, -1, -1):
        line = f"{row} |" + "".join(f"{board[row][col]:3}" for col in range(size)) + " |"
        print(line)
    print(divider)


# ── Main ─────────────────────────────────────────────────────────

def main():
    print("Knight's Tour\n")

    # --- Warnsdorff on full 8x8 ---
    print("Warnsdorff's heuristic (8x8, starting at 0,0):\n")
    result = solve_warnsdorff(0, 0)

    if result:
        show_board(result)
        steps = [result[r][c] for r in range(BOARD_SIZE) for c in range(BOARD_SIZE)]
        assert sorted(steps) == list(range(1, BOARD_SIZE ** 2 + 1))
        print("\nAll 64 squares visited. Tour is valid.")
    else:
        print("No tour found.")

    # --- Backtracking on smaller 5x5 (8x8 would take too long) ---
    print("\n\nBacktracking (5x5, starting at 0,0):\n")

    n = 5
    small_board = [[0] * n for _ in range(n)]
    small_board[0][0] = 1

    def bt(row, col, step):
        if step > n * n:
            return True
        for dr, dc in KNIGHT_MOVES:
            r, c = row + dr, col + dc
            if 0 <= r < n and 0 <= c < n and small_board[r][c] == 0:
                small_board[r][c] = step
                if bt(r, c, step + 1):
                    return True
                small_board[r][c] = 0
        return False

    if bt(0, 0, 2):
        show_board(small_board, size=n)
        print("\nAll 25 squares visited. Tour is valid.")
    else:
        print("No tour found.")


if __name__ == "__main__":
    main()