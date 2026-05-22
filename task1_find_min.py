class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert_recursive(node.right, value)

    def find_min(self):
        if self.root is None:
            return None
        return self._find_min_node(self.root).value

    def _find_min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current


if __name__ == "__main__":
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35]
    
    for val in values:
        bst.insert(val)
    
    min_value = bst.find_min()
    print(f"Task 1 - Minimum value in BST: {min_value}")
    assert min_value == 10, "Test failed: minimum value should be 10"
    print("✓ Task 1 passed")
