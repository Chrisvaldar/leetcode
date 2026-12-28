from collections import deque


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        leave = set()
        q = deque()
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == "O" and (
                    i == 0
                    or j == 0
                    or i == len(board) - 1
                    or j == len(board[0]) - 1
                ):
                    q.append((i, j))
                    leave.add((i, j))

        while q:
            r, c = q.popleft()
            if r - 1 >= 0 and board[r - 1][c] == "O":
                if (r - 1, c) not in leave:
                    q.append((r - 1, c))
                    leave.add((r - 1, c))
            if c - 1 >= 0 and board[r][c - 1] == "O":
                if (r, c - 1) not in leave:
                    q.append((r, c - 1))
                    leave.add((r, c - 1))
            if r + 1 < len(board) and board[r + 1][c] == "O":
                if (r + 1, c) not in leave:
                    q.append((r + 1, c))
                    leave.add((r + 1, c))
            if c + 1 < len(board[0]) and board[r][c + 1] == "O":
                if (r, c + 1) not in leave:
                    q.append((r, c + 1))
                    leave.add((r, c + 1))

        for i in range(len(board)):
            for j in range(len(board[0])):
                if (i, j) not in leave:
                    board[i][j] = "X"


# Time Complexity: O(m * n), BFS complexity, but the edge count is constant (at most 4) and so it is only bounded by the number of nodes, which is just the size of the matrix

# Space Complexity: O(m * n), for the queue and leave. Each node can only ever enter the queue once, since once it enters the leave set (which happens in parallel to appending to the queue), they cannot enter the queue again.
