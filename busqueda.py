def busqueda_lineal(lista, objetivo):
    print("\n--- BUSCA UN ELEMENTO EN LA LISTA USANDO BUSQUEDA LINEAL ---")
    for i, valor in enumerate(lista):
        if valor == objetivo:
            return i
    return -1

def busqueda_binaria_iterativa(lista, objetivo):
    print("\n--- BUSCA UN ELEMENTO EN LA LISTA USANDO BUSQUEDA BINARIA ITERATIVA ---")
    lista_ordenada = sorted(lista) 
    izq, der = 0, len(lista_ordenada) - 1
    while izq <= der:
        mit = (izq + der) // 2
        if lista_ordenada[mit] == objetivo:
            return mit
        elif lista_ordenada[mit] < objetivo:
            izq = mit + 1
        else:
            der = mit - 1
    return -1

def busqueda_binaria_recursiva(lista, objetivo, izq=0, der=None):
    if der is None:
        print("\n--- BUSCA UN ELEMENTO EN LA LISTA USANDO BUSQUEDA BINARIA RECURSIVA ---")
        lista = sorted(lista)  
        der = len(lista) - 1

    if izq > der:
        return -1

    mit = (izq + der) // 2
    if lista[mit] == objetivo:
        return mit
    elif lista[mit] < objetivo:
        return busqueda_binaria_recursiva(lista, objetivo, mit + 1, der)
    else:
        return busqueda_binaria_recursiva(lista, objetivo, izq, mit - 1)



arr = [4, 5, 3, 8, 9]
print("Lista original:", arr)
print("Resultado búsqueda lineal:", busqueda_lineal(arr, 3))
print("Resultado búsqueda binaria iterativa:", busqueda_binaria_iterativa(arr, 3))
print("Resultado búsqueda binaria recursiva:", busqueda_binaria_recursiva(arr, 3))
