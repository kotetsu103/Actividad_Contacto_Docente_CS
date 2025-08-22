def ordenamiento_burbuja(arr):
    print("\n--- ORDENAMIENTO BURBUJA ---")
    n = len(arr)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def ordenamiento_seleccion(arr):
    print("\n--- ORDENAMIENTO SELECCION ---")
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def ordenamiento_insercion(arr):
    print("\n--- ORDENAMIENTO INSERCION ---")
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# Bloque principal
arr = [9, 7, 6, 5, 2]

resultado_burbuja = ordenamiento_burbuja(arr.copy())
print(f"Inicial: {arr}")
print(f"Resultado final: {resultado_burbuja}")

resultado_seleccion = ordenamiento_seleccion(arr.copy())
print(f"Inicial: {arr}")
print(f"Resultado final: {resultado_seleccion}")

resultado_insercion = ordenamiento_insercion(arr.copy())
print(f"Inicial: {arr}")
print(f"Resultado final: {resultado_insercion}")
