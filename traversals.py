# Iterative tree traversals (Microsoft R1 redo)
# Fill in the three functions using a stack, no recursion. Run: python traversals.py


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder(root):
    res = []
    # TODO
    stack = []
    curr = root

    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left

        top = stack.pop()
        res.append(top.val)
        curr = top.right
    return res


def preorder(root):
    res = []
    # TODO
    stack = []
    curr = root
    while curr or stack:
        while curr:
            res.append(curr.val)
            stack.append(curr)
            curr = curr.left
            print("Stack: ", [x.val for x in stack])

        print("Popping")

        top = stack.pop()
        curr = top.right
        print("Res: ", res)
        print("Current: ", curr.val if curr else None)
    return res


def postorder(root):
    res = []
    # TODO
    stack = []
    curr = root
    while curr or stack:
        while curr:
            res.append(curr.val)
            stack.append(curr)
            curr = curr.right
            print("Stack: ", [x.val for x in stack])

        print("Popping")

        top = stack.pop()
        curr = top.left
        print("Res: ", res)
        print("Current: ", curr.val if curr else None)
    res.reverse()
    return res


def build(values):
    """Build a tree from a LeetCode-style level-order list, e.g. [1, None, 2, 3]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    #        1
    #      /   \
    #     2     3
    #    / \   / \
    #   4   5 6   7
    root = build([1, 2, 3, 4, 5, 6, 7])
    print("inorder:  ", inorder(root))
    print("preorder: ", preorder(root))
    print("postorder:", postorder(root))
