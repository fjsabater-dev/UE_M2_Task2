class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None  # Subtree with smaller keys
        self.right = None # Subtree with greater keys

class BinarySearchTree:
    # Iterative methods instead of recursive ones: a degenerated tree (e.g. sequential IDs)
    # would exceed Python's recursion limit (~1000 calls)
    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self): # Allows len(tree)
        return self.size

    def insert(self, key, value):
        new_node = Node(key, value)
        if self.root is None:
            self.root = new_node
            self.size += 1
            return True

        current = self.root
        while True:
            if key == current.key: # Duplicated key: the tree is not modified
                return False
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right
        self.size += 1
        return True

    def search(self, key):
        current = self.root
        while current is not None: # Each step discards a whole subtree
            if key == current.key:
                return current.value
            current = current.left if key < current.key else current.right
        return None

    def inorder(self):
        # In-order traversal (left, node, right) returns the values sorted by key
        values = []
        stack = []
        current = self.root
        while stack or current is not None:
            while current is not None: # Go as far left as possible
                stack.append(current)
                current = current.left
            current = stack.pop()
            values.append(current.value)
            current = current.right
        return values

    def preorder(self):
        # Pre-order traversal (node, left, right): inserting the values in this order rebuilds the same tree
        values = []
        stack = [self.root] if self.root else []
        while stack:
            node = stack.pop()
            values.append(node.value)
            if node.right: # Right first, so the left subtree is processed first
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return values

    def height(self):
        # Number of levels: log2(n) if balanced, n if degenerated into a list
        max_height = 0
        stack = [(self.root, 1)] if self.root else []
        while stack:
            node, depth = stack.pop()
            max_height = max(max_height, depth)
            if node.left:
                stack.append((node.left, depth + 1))
            if node.right:
                stack.append((node.right, depth + 1))
        return max_height
