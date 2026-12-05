# importar el modulo de otro directorio
from src.raizEcuacionSegundoGrado import raiz_ecuacion_segundo_grado
import pytest

@pytest.mark.complejo
def test_raices_complejas():
     assert raiz_ecuacion_segundo_grado(1, 0, 1) == (1j, -1j)

@pytest.mark.complejo
def test_raices_complejas_con_a_negativo():
     assert raiz_ecuacion_segundo_grado(-1, 0, 1) == (-1j, 1j)

@pytest.mark.complejo
def test_raices_complejas_con_b_negativo():
     assert raiz_ecuacion_segundo_grado(1, -2, 5) == (1 + 2j, 1 - 2j)