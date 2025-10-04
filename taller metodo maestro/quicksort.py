def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivote = arr[len(arr) // 2]
    izquierda = [x for x in arr if x < pivote]
    centro = [x for x in arr if x == pivote]
    derecha = [x for x in arr if x > pivote]
    return quick_sort(izquierda) + centro + quick_sort(derecha)

lista = [34, 7, 23, 32, 5, 62, 78, 43, 12, 9]
print("ordenada con quick sort:", quick_sort(lista))
