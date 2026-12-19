# Tree Data Structure – Quick Revision Notes
# 1. What is a Tree?
# A Tree is a non-linear, hierarchical data structure consisting of nodes connected by edges.
# - Root: Topmost node.
# - Parent: Node having child nodes.
# - Child: Node directly connected below a parent.
# - Leaf: Node with no children.
# - Sibling: Nodes sharing the same parent.
# - Ancestor: Any node above a given node.
# - Descendant: Any node below a given node.
# - Subtree: A tree formed from a node and its descendants.
# - Edge: Connection between two nodes.
# - Height: Longest path from a node to a leaf.
# - Depth: Number of edges from root to a node.
# - Level: Usually depth + 1 (root at level 1).
# 2. Types of Trees
# General Tree
# A node can have any number of children.

# Binary Tree
# Each node can have at most two children: left and right.

# Binary Search Tree (BST)
# Left subtree values are smaller; right subtree values are greater than the node (assuming unique keys).

# AVL Tree
# Self-balancing BST. Balance factor must be -1, 0, or +1.

# Heap
# Complete binary tree. Min-heap: parent ≤ children. Max-heap: parent ≥ children.

# Trie
# Stores strings character by character. Useful for autocomplete and prefix searching.


# 3. Binary Tree Types
# - Full: Every node has either 0 or 2 children.
# - Complete: All levels are full except possibly the last, which fills left to right.
# - Perfect: All internal nodes have 2 children and all leaves are at the same level.
# - Balanced: Left and right subtree heights remain within a defined balance constraint.
# - Skewed: Every node has only one child (like a linked list).
# 4. Tree Traversals
# Consider this tree:
#         1
#        / \
#       2   3
#      / \   \
#     4   5   6


# Traversal	Order	Output
# Preorder	Root → Left → Right	1,2,4,5,3,6
# Inorder	Left → Root → Right	4,2,5,1,3,6
# Postorder	Left → Right → Root	4,5,2,6,3,1
# Level Order	Level by level	1,2,3,4,5,6

# Remember:
# - DFS: Preorder, Inorder, Postorder.
# - BFS: Level Order (uses a Queue).
# - DFS commonly uses recursion or a Stack.
# 5. Important Binary Tree Operations
# Operation	Average / Typical	Worst case
# Search (BST)	O(log n)	O(n)
# Insert (BST)	O(log n)	O(n)
# Delete (BST)	O(log n)	O(n)
# Traversal	O(n)	O(n)
# Height calculation	O(n)	O(n)

# For a balanced BST, search, insertion and deletion are O(log n).
# 6. Important BST Concepts

# Searching
# 1. Compare target with current node.
# 2. If equal, return node.
# 3. If smaller, move left.
# 4. If greater, move right.

# Deletion – Three cases:
# 1. Leaf node: Simply remove it.
# 2. One child: Replace node with its child.
# 3. Two children: Replace with inorder successor (smallest in right subtree) or inorder predecessor (largest in left subtree).
# 7. Important Formulas

# For a binary tree:
# - Maximum nodes at level \(L\) (root at level 1): \(2^{L-1}\)
# - Maximum nodes in height \(h\) (height measured in edges): \(2^{h+1}-1\)
# - Minimum height for \(n\) nodes: approximately \(\lceil\log_2(n+1)\rceil-1\) edges.
# - Number of edges in a tree with \(n\) nodes: \(n-1\).

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root=TreeNode(1)
root.left=TreeNode(2)
root.left.right=TreeNode(3)
root.right=TreeNode(4)
root.right.left=TreeNode(5)

# here the function asks for a list which is the inorder traversal of the tree, we initialize a list if it is not defined and if it is then we append to the list, in the end we return the list
def inorderTraversal(root=TreeNode | None,l=None)->list[int]:
  if root is None: # even for an empty list we no root we have to return empty array
    return []
  if l is None: # initialize l if not passed
    l=[]
  inorderTraversal(root.left,l)
  l.append(root.val)
  inorderTraversal(root.right,l)
  return l

def preorderTraversal(self, root: TreeNode | None, l=None) -> list[int]:
    if l is None:
        l=[]
    if root is None:
        return []
    l.append(root.val)
    self.preorderTraversal(root.left,l)
    self.preorderTraversal(root.right,l)
    return l

def postorderTraversal(self, root: TreeNode | None, l=None) -> list[int]:
    if l is None:
        l=[]
    if root is None:
        return []
    self.postorderTraversal(root.left,l)
    self.postorderTraversal(root.right,l)
    l.append(root.val)
    return l

def stackInorderTraversal(self, root: TreeNode | None) -> list[int]:
    result = []
    stack = []
    pointer = root
    while pointer or stack:
        # Go as far left as possible
        while pointer:
            stack.append(pointer)
            pointer = pointer.left
        # Process the node
        pointer = stack.pop()
        result.append(pointer.val)
        
        # Move to the right subtree
        pointer = pointer.right

    return result

def stackPreorderTraversal(self,root=TreeNode | None)->list[int]:
    if root is None:
        return []
    stack=[root]
    result=[]
    while stack:
        pointer=stack.pop()
        result.append(pointer.val)
        # we push right to stack first becuase stack is FIFO i.e. first in first out and preorder traversal is root->left->right so left will get appended after right so therefor gets appended in result first.
        if pointer.right:
            stack.append(pointer.right)
        if pointer.left:
            stack.append(pointer.left)

    return result

# we use 2 stacks 
# first one to get the order in root->right->left
# so when we pop stack2 we get it in preorder i.e. left->right->root
def postorderTraversal(self, root: TreeNode | None, l=None) -> list[int]:
    if root is None:
        return []
        
    stack1=[root]
    stack2=[]
    result=[]
    while stack1:
        pointer=stack1.pop()
        stack2.append(pointer)
        if pointer.left:
            stack1.append(pointer.left)
        if pointer.right:
            stack1.append(pointer.right)
            
    while stack2:
        result.append(stack2.pop().val)
    return result

# Recursive
def maxDepth(self,root:TreeNode | None)->int:
    if not root:
        return 0
    return 1+max(maxDepth(root.left),maxDepth(root.right))

# Iterative 
def maxDepth(self, root: TreeNode | None) -> int:
    if not root:
        return 0
    maxD=0
    stack=[(root,1)]
    while stack:
        pointer, depth=stack.pop()
        if pointer.left:
            stack.append((pointer.left, depth+1))            
        if pointer.right:
        
            stack.append((pointer.right, depth+1))
    maxD=max(maxD, depth)
    return maxD

# maintain a stack of whichever node we iterate,
# if node has left or right subtree we swap them then append those subtree to stack as well
# keep doing it, till there is something in stack
def invertTree(self, root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return None
    stack = [root]
    while stack:
        pointer=stack.pop()
        temp=pointer.right
        pointer.right=pointer.left
        pointer.left=temp
        if pointer.left:
            stack.append(pointer.left)
        if pointer.right:
            stack.append(pointer.right)
    return root 

# invert using recursion
def invertTree(self, root: TreeNode | None) -> TreeNode | None:
    if root is None:
        return None

    root.left, root.right = root.right, root.left
    self.invertTree(root.left)
    self.invertTree(root.right)
    return root 

# The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.
# The length of a path between two nodes is represented by the number of edges between them.

def diameter(self, root:TreeNode| None)-> int:
    if not root:
        return 0
    maxD=0
    # we declare a function which calcs depth of a path
    def depth(self, node:TreeNode | None)-> int:
        nonlocal maxD # this means this function can update variable declared in its parent function
        if not root:
            return 0
        # we rucersiverly go down the tree and store the result in variables
        left=depth(root.left)
        right=depth(root.right)
        # diameter is the sum of left edges and right edges
        maxD=max(maxD, left+right)
        # we return 1+ max of left and right because the depth function is calc the depth of the left and right subtree
        return 1 + max(left,right)
    depth(root)
    return maxD


def isBalanced(self, root: TreeNode | None) -> bool:
    if not root:
        return True
    def depth(node: TreeNode | None): # calc depth of each subtree
        if not node:
            return 0 # return 0 if subtree doesnt exist

        left = depth(node.left) # left subtree
        right = depth(node.right) # right subtree
        
        if left == -1 or right == -1: # -1 means that a subtree somewhere below the current node is already unbalanced. We don't need to calculate its height anymore, so we propagate -1 upwards.
            return -1
            
        if abs(left-right) > 1: # if diff in height is > 1, we return -1
            return -1

        return 1 + max(left, right) # height of a tree is height of its longest subtree
    return depth(root) != -1 # if any subtree anywhere is unbalanced it will return -1 i.e. unbalanced therefore False, else True

def sameTree(p: TreeNode | None, q: TreeNode | None)->bool:
    def match(n1: TreeNode | None,n2: TreeNode | None):
        if not n1 and not n2:
            return True
        if not n1 or not n2:
            return False
        if n1.val !==n2.val:
            return False
        left=match(n1.left,n2.left)
        right=match(n1.right,n2.right)
        return left and right
    return match(p,q)


class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        def same(n1, n2):
            # Both empty means they match.
            if not n1 and not n2:
                return True

            # Only one empty means they don't match.
            if not n1 or not n2:
                return False

            # Values must match.
            if n1.val != n2.val:
                return False

            # Compare left and right children recursively.
            left = same(n1.left, n2.left)
            right = same(n1.right, n2.right)

            return left and right

        def checkSubTree(node):
            # No node means nothing to search.
            if not node:
                return False

            # Try matching the entire subtree from this node.
            if same(node, subRoot):
                return True

            # If it doesn't match, search the left and right sides.
            return (
                checkSubTree(node.left) or
                checkSubTree(node.right)
            )

        return checkSubTree(root)

