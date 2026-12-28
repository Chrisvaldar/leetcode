from collections import defaultdict, deque


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        reach = defaultdict(set)
        q = deque()
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if (
                    i == 0
                    or j == 0
                    or i == len(heights) - 1
                    or j == len(heights[0]) - 1
                ):
                    q.append((i, j))
                if i == 0 or j == 0:
                    reach[(i, j)].add("P")
                if i == len(heights) - 1 or j == len(heights[0]) - 1:
                    reach[(i, j)].add("A")

        while q:
            r, c = q.popleft()
            effect = reach[(r, c)]
            if r - 1 >= 0 and heights[r][c] <= heights[r - 1][c]:
                flag = False
                for thing in effect:
                    if thing not in reach[(r - 1, c)]:
                        reach[(r - 1, c)].add(thing)
                        flag = True
                if flag:
                    q.append((r - 1, c))
            if r + 1 < len(heights) and heights[r][c] <= heights[r + 1][c]:
                flag = False
                for thing in effect:
                    if thing not in reach[(r + 1, c)]:
                        reach[(r + 1, c)].add(thing)
                        flag = True
                if flag:
                    q.append((r + 1, c))
            if c - 1 >= 0 and heights[r][c] <= heights[r][c - 1]:
                flag = False
                for thing in effect:
                    if thing not in reach[(r, c - 1)]:
                        reach[(r, c - 1)].add(thing)
                        flag = True
                if flag:
                    q.append((r, c - 1))
            if c + 1 < len(heights[0]) and heights[r][c] <= heights[r][c + 1]:
                flag = False
                for thing in effect:
                    if thing not in reach[(r, c + 1)]:
                        reach[(r, c + 1)].add(thing)
                        flag = True
                if flag:
                    q.append((r, c + 1))
        res = []
        for pair in reach:
            i, j = pair
            if reach[(i, j)] == {"A", "P"}:
                res.append([i, j])
        return res


# Time complexity: O(m *n), normally BFS is O(V + E) but in this case we know edges will always be 4 at each node so then it's just O(V) which is m*n, since this is not an nxn matrix

# Space complexity: O(m * n), storing all nodes in queue and also the reach dict. technically, each node is able to be enqueued multiple times, but it only does so if there is a new letter (A or P), which means it can be enqueued at most 3 times, which is constant, hence space stays m * n
