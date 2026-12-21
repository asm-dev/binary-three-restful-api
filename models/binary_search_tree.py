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

    def __len__(self):
        return sum(1 for _ in self._iter_nodes())

    def __contains__(self, key):
        return self.search(key) is not None

    def _iter_nodes(self):
        stack = [self.root] if self.root else []
        while stack:
            node = stack.pop()
            yield node
            stack.extend(n for n in (node.left, node.right) if n)

    def height(self):
        """Number of levels (0 for an empty tree). Shows how balanced the tree is."""
        height, level = 0, [self.root] if self.root else []
        while level:
            height += 1
            level = [c for n in level for c in (n.left, n.right) if c]
        return height

    def print_tree(self):
        """Print the tree sideways: right subtree on top, root at the left."""
        lines = []
        stack = [(self.root, 0)]
        while stack:
            node, depth = stack.pop()
            if node is None:
                continue
            if isinstance(node, str):
                lines.append(node)
                continue
            # pushed in reverse so the right branch is printed first
            stack.append((node.left, depth + 1))
            stack.append(("    " * depth + str(node.key), depth))
            stack.append((node.right, depth + 1))
        print("\n".join(lines))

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
