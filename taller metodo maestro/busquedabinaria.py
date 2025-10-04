def busqueda_binaria(arr, x):
    inicio, fin = 0, len(arr) - 1
    while inicio <= fin:
        mid = (inicio + fin) // 2
        if arr[mid] == x:
            return mid
        elif arr[mid] < x:
            inicio = mid + 1
        else:
            fin = mid - 1
    return -1

lista = [34, 7, 23, 32, 5, 62, 78, 43, 12, 9]
lista.sort()
print("lista ordenada:", lista)
#aqui lo hice con el nuumero 32 de ejemplo pero se puede cambiar al numero que quiera
pos = busqueda_binaria(lista, 62)
print("elemento 32 encontrado en la posicioon:", pos+1)#me toco ponerle +1 porque como se cuenta desde 0
