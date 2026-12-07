import heapq


def cookies(k, A):
    # Convertimos la lista A en un Min-Heap en tiempo O(n)
    # Esto garantiza que A[0] siempre sea la galleta menos dulce
    heapq.heapify(A)
    operations = 0

    # Mientras la galleta menos dulce sea menor que k y tengamos al menos 2 galletas
    while len(A) > 1 and A[0] < k:
        # Extraemos las dos galletas con menor dulzura (O(log n) cada una)
        least_sweet = heapq.heappop(A)
        second_least_sweet = heapq.heappop(A)

        # Aplicamos la formula del enunciado y reinsertamos en el heap (O(log n))
        new_cookie = least_sweet + 2 * second_least_sweet
        heapq.heappush(A, new_cookie)
        operations += 1

    # Verificamos si al final la galleta menos dulce cumple con ser >= k
    if A and A[0] >= k:
        return operations
    return -1


if __name__ == "__main__":
    n, k = map(int, input().strip().split())
    A = list(map(int, input().strip().split()))
    print(cookies(k, A))
