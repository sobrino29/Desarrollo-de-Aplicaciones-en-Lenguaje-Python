# Fase 3 · ControlGastos y el estado calculado
import pytest

from control_gastos.control import ControlGastos
from control_gastos.gasto import Gasto


@pytest.fixture
def control():
    return ControlGastos(100)


def test_control_empieza_sin_gastos(control):
    assert control.total_gastado == 0
    assert control.restante == 100


@pytest.mark.parametrize("presupuesto", [0, -50, "mucho", None])
def test_presupuesto_no_valido(presupuesto):
    with pytest.raises(ValueError):
        ControlGastos(presupuesto)


def test_solo_se_pueden_añadir_gastos(control):
    with pytest.raises(ValueError):
        control.añadir("un café")


def test_total_gastado_y_restante(control):
    control.añadir(Gasto("Cine", 10))
    control.añadir(Gasto("Cena", 15))

    assert control.total_gastado == 25
    assert control.restante == 75


def test_total_gastado_es_solo_lectura(control):
    with pytest.raises(AttributeError):
        control.total_gastado = 0


def test_restante_es_solo_lectura(control):
    with pytest.raises(AttributeError):
        control.restante = 1000


def test_no_excedido_dentro_del_presupuesto(control):
    control.añadir(Gasto("Cena", 100))

    assert control.excedido is False


def test_excedido_cuando_se_supera_el_presupuesto(control):
    control.añadir(Gasto("Viaje", 150))

    assert control.excedido is True
    assert control.restante == -50