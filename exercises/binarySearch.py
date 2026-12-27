def binary_search(lista, item):
    lower = 0
    higher = len(lista) - 1

    while lower <= higher:
        mid = (lower + higher) // 2
        guess = lista[mid]

        if guess == item:
            return mid

        if guess > item:
            higher = mid - 1
        else:
            lower = mid + 1

    return None


my_list = [2, 5, 8, 12, 16, 21, 27, 34, 42, 50]

print(binary_search(my_list, 42))
print(binary_search(my_list, 8))