postorder  = [9, 15, 7, 20, 3]

inorder = [9,3,15,20,7]

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def filter(postorder, inorder):
    inorder_set = set(inorder)
    return [x for x in postorder if x in inorder_set]

def split_array(arr, value):
    index = arr.index(value)
    left = arr[:index]
    right = arr[index + 1:]

    return left, right

def construct_tree(inorder, postorder):
    if not postorder:
        return None
    
    currentValue = postorder[-1]
    print(currentValue)
    print(f"postorder: {postorder}")
    print(f"inorder: {inorder}")

    currentNode = Node(currentValue)

    left_inorder, right_inorder = split_array(inorder, currentValue)
    print(f"left in_order: {left_inorder}")
    print(f"right in_order: {right_inorder}")
    
    if len(left_inorder):
        left_postorder = filter(postorder, left_inorder)
        
        print(f"left post_order: {left_postorder}")
        currentNode.left = construct_tree(left_inorder, left_postorder)
        print(f"currrent: {currentNode.value} has left as {currentNode.left.value}")


    if len(right_inorder):
        right_postorder = filter(postorder, right_inorder)
        
        print(f"right post_order: {right_postorder}")
        currentNode.right = construct_tree(right_inorder, right_postorder)
        print(f"currrent: {currentNode.value} has right as {currentNode.right.value}")
    
    return currentNode


def inorder_traversal(root, result):
    if root is None:
        return

    inorder_traversal(root.left, result)
    result.append(root.value)
    inorder_traversal(root.right, result)


root = construct_tree(inorder, postorder)
print(root.left.value)
print(root.right.value)

result = []
inorder_traversal(root, result)
print(result)
