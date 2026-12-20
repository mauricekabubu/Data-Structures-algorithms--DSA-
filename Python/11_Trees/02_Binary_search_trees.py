# Python Binary Search Trees

# Traversal of a Binary Search Tree
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        
def inOrderTraversal(node):
    if node is None:
        return
    
    inOrderTraversal(node.left)
    print(node.data, end=", ")
    inOrderTraversal(node.right)
        
root = TreeNode(13)
node7 = TreeNode(7)
node15 = TreeNode(15)
node3 = TreeNode(3)
node8 = TreeNode(8)
node14 = TreeNode(14)
node19 = TreeNode(19)
node18 = TreeNode(18)

root.left = node7
root.right = node15

node7.left = node3
node7.right = node8

node15.left = node14
node15.right = node19

node19.left = node18

# Traverse
inOrderTraversal(root)

## Search for a Value in a BST
# Search the Tree for the value "13"

def search(node, target):
    if node is None:
        return None
    
    elif node.data == target:
        return node
    
    elif target < node.data:
        return search(node.left, target)
    
    else:
        return search(node.right, target)
    
# Search for a value
result = search(root, 13)
if result:
    print(f"Found the node with the value: {result.data}")
else:
    print("Value not found in the BTS")

## Insert a Node in a BST
def insert(node, data):
    if node is None:
        return TreeNode(data)
    
    else: 
        if data < node.data:
            node.left = insert(node.left, data)
            
        elif data > node.data:
            node.right = insert(node.right, data)
            
    return node

# Inserting a new value into the BTS
insert(root, 10)

## Find The Lowest Value in a BST Subtree
# Find the lowest value in a BST subtree
def minValueNode(node):
    current = node
    while current.left is not None:
        current = current.left
        
    return current

# Find the lowest
print(f"\nLowest Value: {minValueNode(root).data}")

## Delete a Node in a BST
def delete(node, data):
    if not node:
        return None
    
    if data < node.data:
        node.left = delete(node.left, data)
    elif data > node.data:
        node.right = delete(node.right, data)
    else:
        # Node with only one child or no child
        if not node.left:
            temp = node.right 
            node = None
            return temp
        elif not node.right:
            temp = node.left
            node = None
            return temp
        
        # Node with two children, get the in-order successor
        node.data = minValueNode(node.right).data
        node.right = delete(node.right, node.data)
        
    return node

# Delete node 15
delete(root, 15)

