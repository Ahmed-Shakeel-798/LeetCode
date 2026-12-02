# preorder  = [3, 9, 15, 7, 20]
# inorder = [15, 9, 7, 3, 20]

# preorder = [1, 2, 3, 4]
# inorder  = [4, 3, 2, 1]

# preorder = [1, 2, 3, 4]
# inorder  = [1, 2, 3, 4]

preorder = [8, 4, 2, 6, 12, 10, 14]
inorder  = [2, 4, 6, 8, 10, 12, 14]

# Preorder tells you which node is the root first.
# Inorder tells you which nodes belong to the left and right subtrees.
# Together, they give you enough structural information to reconstruct the tree (assuming distinct values).

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def filter_array(arr1, arr2):
    lookup = set(arr2)
    return [value for value in arr1 if value in lookup]

def split_array(arr, value):
    index = arr.index(value)
    left = arr[:index]
    right = arr[index + 1:]

    return left, right

def construct_tree(preorder, inorder):
    current = Node(preorder[0])
    print(current.value)

    current_left_inorder, current_right_inorder = split_array(inorder, current.value)

    print(f"current left inorder: {current_left_inorder}")
    print(f"current right inorder: {current_right_inorder}")

    if len(current_left_inorder) > 0:
        current_left_preorder = filter_array(preorder, current_left_inorder)
        print(f"current left pre order: {current_left_preorder}")

        current.left = construct_tree(current_left_preorder, current_left_inorder)

    if len(current_right_inorder) > 0:
        current_right_preorder = filter_array(preorder, current_right_inorder)
        print(f"current right pre order: {current_right_preorder}")
        
        current.right = construct_tree(current_right_preorder, current_right_inorder)

    return current

def preorder_traversal(root, result):
    if root is None:
        return

    result.append(root.value)
    preorder_traversal(root.left, result)
    preorder_traversal(root.right, result)

def inorder_traversal(root, result):
    if root is None:
        return

    inorder_traversal(root.left, result)
    result.append(root.value)
    inorder_traversal(root.right, result)


root = construct_tree(preorder, inorder)

print(root.value)

result = []
preorder_traversal(root, result)
print(result)

result = []
inorder_traversal(root, result)
print(result)