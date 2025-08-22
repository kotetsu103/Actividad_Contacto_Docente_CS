import pytest
from busqueda import busqueda_lineal, busqueda_binaria_iterativa, busqueda_binaria_recursiva

# ===========================
# TESTS BÚSQUEDA NORMAL
# ===========================
@pytest.mark.parametrize("func", [busqueda_lineal, busqueda_binaria_iterativa, busqueda_binaria_recursiva])
def test_busqueda_valida(func):
    lista = [4, 5, 3, 8, 9]
    resultado = func(lista, 9)
    assert resultado in [lista.index(9), 4] 
    resultado = func(lista, 3)
    assert resultado in [lista.index(3), 0]  
    resultado = func(lista, 5)
    assert resultado in [lista.index(5), 2]
    assert func(lista, 10) == -1

# ===========================
# TEST LISTA VACÍA
# ===========================
@pytest.mark.parametrize("func", [busqueda_binaria_iterativa, busqueda_binaria_recursiva])
def test_lista_vacia(func):
    assert func([], 5) == -1

# ===========================
# TEST ELEMENTO PRIMERO Y ÚLTIMO
# ===========================
@pytest.mark.parametrize("func", [busqueda_binaria_iterativa, busqueda_binaria_recursiva])
def test_primer_y_ultimo(func):
    lista = [10, 20, 30, 40, 50]
    assert func(lista, 10) == 0 
    assert func(lista, 50) == 4

# ===========================
# TEST LISTA CON DUPLICADOS
# ===========================
@pytest.mark.parametrize("func", [busqueda_binaria_iterativa, busqueda_binaria_recursiva])
def test_lista_duplicados(func):
    lista = [2, 4, 4, 4, 9]
    resultado = func(lista, 4)
    assert resultado in [1, 2, 3]

# ===========================
# TESTS DE EXCEPCIONES
# ===========================
@pytest.mark.parametrize("func", [busqueda_binaria_iterativa, busqueda_binaria_recursiva])
def test_busqueda_tipo_error(func):
    with pytest.raises(TypeError):
        func([1, "hola", 3], 2)
