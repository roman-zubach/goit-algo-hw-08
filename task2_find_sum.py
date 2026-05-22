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

    def find_sum(self):
        return self._find_sum_recursive(self.root)

    def _find_sum_recursive(self, node):
        if node is None:
            return 0
        return node.value + self._find_sum_recursive(node.left) + self._find_sum_recursive(node.right)


if __name__ == "__main__":
    bst = BinarySearchTree()
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35]
    
    for val in values:
        bst.insert(val)
    
    total_sum = bst.find_sum()
    expected_sum = sum(values)
    print(f"Task 2 - Sum of all values in BST: {total_sum}")
    print(f"Expected sum: {expected_sum}")
    assert total_sum == expected_sum, f"Test failed: sum should be {expected_sum}"
    print("✓ Task 2 passed")
