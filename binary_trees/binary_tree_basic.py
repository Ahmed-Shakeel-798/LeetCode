class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert_recursive(self.root, value)

    def _insert_recursive(self, root, value):
        if root is None:
            return Node(value)

        if value < root.value:
            root.left = self._insert_recursive(root.left, value)
        else:   
            root.right = self._insert_recursive(root.right, value)

        return root

    def search(self, value):
        return self._search_recursive(self.root, value)

    def _search_recursive(self, root, value):
        if root is None or root.value == value:
            return root

        if value < root.value:
            return self._search_recursive(root.left, value)

        return self._search_recursive(root.right, value)

    def delete(self, value):
        pass

    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, root, result):
        if root is None:
            return

        self._inorder_recursive(root.left, result)
        result.append(root.value)
        self._inorder_recursive(root.right, result)

    def preorder(self):
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, root, result):
        if root is None:
            return

        result.append(root.value)
        self._preorder_recursive(root.left, result)
        self._preorder_recursive(root.right, result)

    def postorder(self):
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, root, result):
        if root is None:
            return

        self._postorder_recursive(root.left, result)
        self._postorder_recursive(root.right, result)
        result.append(root.value)

    def level_order(self):
        pass

    def find_min(self):
        pass

    def find_max(self):
        pass

    def height(self):
        pass

    def size(self):
        pass

    def is_empty(self):
        pass


arr = [7, 3, 9, 1, 5, 8, 2]

bst = BinarySearchTree()
for value in arr:
    bst.insert(value)

result_inorder = bst.inorder()
print("Inorder Traversal:", result_inorder)

result_preorder = bst.preorder()
print("Preorder Traversal:", result_preorder)

result_postorder = bst.postorder()
print("Postorder Traversal:", result_postorder)

node = bst.search(9)
if node:
    print(f"Node with value {node.value} found.")
    print(f"Left child: {node.left.value if node.left else None}")
    print(f"Right child: {node.right.value if node.right else None}")
else:
    print("Node not found.")