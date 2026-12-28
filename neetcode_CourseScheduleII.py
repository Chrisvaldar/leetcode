from collections import deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        class Node:
            def __init__(self, val):
                self.val = val
                self.next = []
                self.incount = 0

        res = []
        nodes = [Node(i) for i in range(numCourses)]

        for prereq in prerequisites:
            a, b = prereq
            nodes[b].next.append(a)
            nodes[a].incount += 1

        q = deque()
        for node in nodes:
            if node.incount == 0:
                q.append(node)

        while q:
            curr = q.popleft()
            for neighbor in curr.next:
                nodes[neighbor].incount -= 1
                if nodes[neighbor].incount == 0:
                    q.append(nodes[neighbor])
            res.append(curr.val)
        for node in nodes:
            if node.incount != 0:
                return []
        return res


# Time Complexity: O(n + p), even though it looks like we're going thorugh all the nodes multiple times, the BFS loop only handles each node once cause we only take the ones that have 0 incount at each time. Each course (n) is queued once and each prerequisite (p) is followed once

# Space Complexity: O(n + p), store the different nodes and the queue (which again only stores each node once). Ofc, we're also storing all of the connections inside our Node class's .next so hence n + p.
