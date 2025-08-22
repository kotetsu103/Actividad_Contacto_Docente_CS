import pytest
from ordenamiento import ordenamiento_burbuja, ordenamiento_seleccion, ordenamiento_insercion

# ===========================
# TESTS ORDENAMIENTO BURBUJA
# ===========================
def test_ordenamiento_burbuja():
    assert ordenamiento_burbuja([9, 7, 6, 5, 2]) == [2, 5, 6, 7, 9]
    assert ordenamiento_burbuja([3, 1, 2]) == [1, 2, 3]
    assert ordenamiento_burbuja([1]) == [1]
    assert ordenamiento_burbuja([]) == []
    assert ordenamiento_burbuja([5, 5, 5]) == [5, 5, 5]

# ===========================
# TESTS ORDENAMIENTO SELECCIÓN
# ===========================
def test_ordenamiento_seleccion():
    assert ordenamiento_seleccion([9, 7, 6, 5, 2]) == [2, 5, 6, 7, 9]
    assert ordenamiento_seleccion([3, 1, 2]) == [1, 2, 3]
    assert ordenamiento_seleccion([1]) == [1]
    assert ordenamiento_seleccion([]) == []
    assert ordenamiento_seleccion([5, 5, 5]) == [5, 5, 5]

# ===========================
# TESTS ORDENAMIENTO INSERCIÓN
# ===========================
def test_ordenamiento_insercion():
    assert ordenamiento_insercion([9, 7, 6, 5, 2]) == [2, 5, 6, 7, 9]
    assert ordenamiento_insercion([3, 1, 2]) == [1, 2, 3]
    assert ordenamiento_insercion([1]) == [1]
    assert ordenamiento_insercion([]) == []
    assert ordenamiento_insercion([5, 5, 5]) == [5, 5, 5]

# ===========================
# TESTS DE EXCEPCIONES
# ===========================
def test_ordenamiento_burbuja_error():
    with pytest.raises(TypeError):
        ordenamiento_burbuja([3, "hola", 2])

def test_ordenamiento_seleccion_error():
    with pytest.raises(TypeError):
        ordenamiento_seleccion([3, "hola", 2])

def test_ordenamiento_insercion_error():
    with pytest.raises(TypeError):
        ordenamiento_insercion([3, "hola", 2])