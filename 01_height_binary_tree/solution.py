class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def create(self, val):
        if self.root is None:
            self.root = Node(val)
        else:
            current = self.root
            while True:
                if val < current.info:
                    if current.left:
                        current = current.left
                    else:
                        current.left = Node(val)
                        break
                elif val > current.info:
                    if current.right:
                        current = current.right
                    else:
                        current.right = Node(val)
                        break
                else:
                    break


def height(root):
    # Caso base: si llegamos a un nodo vacio (None), retornamos -1
    # porque la altura se mide por aristas, no por cantidad de nodos.
    if root is None:
        return -1

    # Calculamos recursivamente la altura del subarbol izquierdo y derecho
    left_height = height(root.left)
    right_height = height(root.right)

    # Tomamos la rama mas larga y sumamos 1 por la arista del nodo actual
    return 1 + max(left_height, right_height)


if __name__ == "__main__":
    tree = BinarySearchTree()
    t = int(input().strip())
    arr = list(map(int, input().strip().split()))

    for i in range(t):
        tree.create(arr[i])

    print(height(tree.root))
