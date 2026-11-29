"""
Binary Tree practice file.

Everything you need is here: a Node class, a BinaryTree class, helpers
to build trees from lists, traversals, and a pretty-printer.

YOUR TASK: implement `is_complete()` near the bottom, then run:
    python binary_tree.py
"""

from collections import deque


# ---------------------------------------------------------------------------
# Node: the basic building block of the tree
# ---------------------------------------------------------------------------
class Node:
    def __init__(self, value):
        self.value = value   # the data stored in this node
        self.left = None     # reference to the left child (or None)
        self.right = None    # reference to the right child (or None)

    def __repr__(self):
        return f"Node({self.value})"


# ---------------------------------------------------------------------------
# BinaryTree: wraps the root node and provides useful operations
# ---------------------------------------------------------------------------
class BinaryTree:
    def __init__(self, root=None):
        self.root = root  # root is a Node, or None for an empty tree

    # ----------------------------------------------------------------------
    # Building trees
    # ----------------------------------------------------------------------
    @classmethod
    def from_list(cls, values):
        """
        Build a tree from a level-order list, where None means "no node here".

        Example: [1, 2, 3, None, 5] builds:
                1
               / \\
              2   3
               \\
                5

        This is the same format LeetCode uses. Children of a missing node
        are simply not listed (they're skipped, not padded with None).
        """
        if not values or values[0] is None:
            return cls(None)

        root = Node(values[0])
        queue = deque([root])  # nodes waiting to receive children
        i = 1                  # index of the next value to place

        while queue and i < len(values):
            current = queue.popleft()

            # Attach left child (if the slot isn't None)
            if i < len(values) and values[i] is not None:
                current.left = Node(values[i])
                queue.append(current.left)
            i += 1

            # Attach right child (if the slot isn't None)
            if i < len(values) and values[i] is not None:
                current.right = Node(values[i])
                queue.append(current.right)
            i += 1

        return cls(root)

    def insert_level_order(self, value):
        """
        Insert a value at the first empty spot in level order
        (top to bottom, left to right). Inserting only this way
        always keeps the tree complete.
        """
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return

        queue = deque([self.root])
        while queue:
            current = queue.popleft()

            if current.left is None:      # first free left slot -> use it
                current.left = new_node
                return
            queue.append(current.left)

            if current.right is None:     # first free right slot -> use it
                current.right = new_node
                return
            queue.append(current.right)

    # ----------------------------------------------------------------------
    # Traversals (each returns a list of values)
    # ----------------------------------------------------------------------
    def preorder(self):
        """Root -> Left -> Right"""
        result = []

        def walk(node):
            if node is None:
                return
            result.append(node.value)
            walk(node.left)
            walk(node.right)

        walk(self.root)
        return result

    def inorder(self):
        """Left -> Root -> Right"""
        result = []

        def walk(node):
            if node is None:
                return
            walk(node.left)
            result.append(node.value)
            walk(node.right)

        walk(self.root)
        return result

    def postorder(self):
        """Left -> Right -> Root"""
        result = []

        def walk(node):
            if node is None:
                return
            walk(node.left)
            walk(node.right)
            result.append(node.value)

        walk(self.root)
        return result

    def level_order(self):
        """Breadth-first: visit level by level, left to right (uses a queue)."""
        if self.root is None:
            return []
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    # ----------------------------------------------------------------------
    # Basic properties
    # ----------------------------------------------------------------------
    def height(self):
        """Number of levels. Empty tree = 0, single node = 1."""
        def h(node):
            if node is None:
                return 0
            return 1 + max(h(node.left), h(node.right))
        return h(self.root)

    def size(self):
        """Total number of nodes."""
        def count(node):
            if node is None:
                return 0
            return 1 + count(node.left) + count(node.right)
        return count(self.root)

    # ----------------------------------------------------------------------
    # Pretty printing (sideways: root on the left, right subtree on top)
    # ----------------------------------------------------------------------
    def display(self):
        if self.root is None:
            print("(empty tree)")
            return

        def show(node, prefix="", is_left=True):
            if node.right:
                show(node.right, prefix + ("│   " if is_left else "    "), False)
            print(prefix + ("└── " if is_left else "┌── ") + str(node.value))
            if node.left:
                show(node.left, prefix + ("    " if is_left else "│   "), True)

        show(self.root)

    # ======================================================================
    # YOUR PRACTICE FUNCTION
    # ======================================================================
    def is_complete(self):
        """
        Return True if the tree is a COMPLETE binary tree, else False.

        Definition:
          - Every level is completely filled, except possibly the last.
          - Nodes in the last level are as far LEFT as possible.
          - An empty tree counts as complete.

        Complete:            NOT complete:
              1                    1
             / \\                  / \\
            2   3                2   3
           / \\                    \\
          4   5                    5     <- gap on the left of 5

        Hints (only read if stuck!):
          1. Think about level-order (BFS) traversal.
          2. What does it mean if you see a real node AFTER a missing one?
        """
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            if node is None:
                while queue:
                    if queue.popleft() is not None:
                        return False
            else:
                queue.append(node.left)
                queue.append(node.right)

        return True


# ---------------------------------------------------------------------------
# Test cases for is_complete()
# ---------------------------------------------------------------------------
def run_tests():
    # (level-order list, expected answer, description)
    cases = [
        ([],                               True,  "empty tree"),
        ([1],                              True,  "single node"),
        ([1, 2],                           True,  "only left child"),
        ([1, None, 3],                     False, "only right child"),
        ([1, 2, 3],                        True,  "perfect, 2 levels"),
        ([1, 2, 3, 4, 5, 6, 7],            True,  "perfect, 3 levels"),
        ([1, 2, 3, 4, 5],                  True,  "last level filled from left"),
        ([1, 2, 3, 4, 5, 6],               True,  "last level missing only far right"),
        ([1, 2, 3, None, 5],               False, "gap before 5"),
        ([1, 2, 3, 4, None, 6],            False, "gap between 4 and 6"),
        ([1, 2, 3, None, None, 6, 7],      False, "left subtree's children missing"),
        ([1, 2, None, 4],                  False, "level 2 not full but level 3 exists"),
        ([1, 2, 3, 4, 5, 6, 7, 8],         True,  "4th level starts on far left"),
        ([1, 2, 3, 4, 5, 6, 7, None, 9],   False, "4th level has gap on far left"),
    ]

    passed = 0
    for values, expected, description in cases:
        tree = BinaryTree.from_list(values)
        try:
            got = tree.is_complete()
        except NotImplementedError as e:
            print(f"Not implemented yet: {e}")
            return

        ok = got == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {description:40} {values}  expected={expected} got={got}")
        if not ok:
            tree.display()

    print(f"\n{passed}/{len(cases)} tests passed")


if __name__ == "__main__":
    # Quick demo of the tree tools
    demo = BinaryTree.from_list([1, 2, 3, 4, 5, None, 7])
    print("Demo tree:")
    demo.display()
    print("preorder:   ", demo.preorder())
    print("inorder:    ", demo.inorder())
    print("postorder:  ", demo.postorder())
    print("level order:", demo.level_order())
    print("height:", demo.height(), " size:", demo.size())
    print()

    # Your practice tests
    run_tests()
