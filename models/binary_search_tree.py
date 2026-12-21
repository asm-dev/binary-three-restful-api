"""Binary search tree keyed by integer id (iterative: safe for degenerate/sorted input)."""


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        """Insert a key. Raises ValueError if the key already exists."""
        if self.root is None:
            self.root = Node(key, value)
            return
        current = self.root
        while True:
            if key == current.key:
                raise ValueError("Duplicate keys are not allowed.")
            side = "left" if key < current.key else "right"
            child = getattr(current, side)
            if child is None:
                setattr(current, side, Node(key, value))
                return
            current = child

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.key:
                return current.value
            current = current.left if key < current.key else current.right
        return None

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, current, key):
        # Recursion depth is bounded by tree height; only used for deletion.
        if current is None:
            return None
        if key < current.key:
            current.left = self._delete(current.left, key)
        elif key > current.key:
            current.right = self._delete(current.right, key)
        else:
            if current.left is None:
                return current.right
            if current.right is None:
                return current.left
            successor = current.right
            while successor.left is not None:
                successor = successor.left
            current.key, current.value = successor.key, successor.value
            current.right = self._delete(current.right, successor.key)
        return current

    def to_list(self):
        """Values in ascending key order (iterative in-order traversal)."""
        result, stack, current = [], [], self.root
        while stack or current:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.value)
            current = current.right
        return result
