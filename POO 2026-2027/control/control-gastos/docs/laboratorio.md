## Fase 1 · La clase `Gasto` protege su estado

**Objetivo:** que sea imposible crear o modificar un gasto con datos incoherentes.

### Paso 1. Los tests

`tests/test_gasto.py`

```
import pytest

from control_gastos.gasto import Gasto


def test_gasto_se_crea_con_sus_datos():
    gasto = Gasto("Café", 1.5, "comida")

    assert gasto.concepto == "Café"
    assert gasto.cantidad == 1.5
    assert gasto.categoria == "comida"


def test_categoria_por_defecto_es_otros():
    assert Gasto("Regalo", 20).categoria == "otros"


def test_concepto_elimina_espacios_exteriores():
    assert Gasto("  Café  ", 1.5).concepto == "Café"


@pytest.mark.parametrize("concepto", ["", "   ", 25, None])
def test_concepto_no_valido(concepto):
    with pytest.raises(ValueError):
        Gasto(concepto, 10)


@pytest.mark.parametrize("cantidad", [0, -5, "diez", None, True])
def test_cantidad_no_valida(cantidad):
    with pytest.raises(ValueError):
        Gasto("Café", cantidad)


def test_categoria_se_normaliza():
    assert Gasto("Café", 1.5, "  COMIDA ").categoria == "comida"


def test_categoria_desconocida_se_rechaza():
    with pytest.raises(ValueError):
        Gasto("Café", 1.5, "banana")


def test_validacion_tambien_al_modificar():
    gasto = Gasto("Café", 1.5)

    with pytest.raises(ValueError):
        gasto.cantidad = -3
```

**NoteNovedad:&#xA0;**`@pytest.mark.parametrize`

Ejecuta **el mismo test** una vez por cada valor de la lista. Así probamos cuatro conceptos no válidos sin escribir cuatro funciones. Al ejecutar, pytest muestra cada caso por separado.

Ejecuta `uv run pytest`. Deberías ver errores de importación: todavía no existe `Gasto`.

### Paso 2. El constructor y el concepto

`src/control_gastos/gasto.py`

```
CATEGORIAS_VALIDAS = ("comida", "transporte", "ocio", "hogar", "otros")


class Gasto:
    def __init__(self, concepto: str, cantidad: float, categoria: str = "otros") -> None:
        self.concepto = concepto
        self.cantidad = cantidad
        self.categoria = categoria

    @property
    def concepto(self) -> str:
        return self._concepto

    @concepto.setter
    def concepto(self, nuevo_concepto: str) -> None:
        if not isinstance(nuevo_concepto, str):
            raise ValueError("El concepto debe ser una cadena de texto")

        if not nuevo_concepto.strip():
            raise ValueError("El concepto no puede estar vacío")

        self._concepto = nuevo_concepto.strip()
```

Observa que en el constructor usamos `self.concepto = concepto` (sin guion bajo). Así la validación se aplica **también al crear** el objeto.

### Paso 3. Ahora te toca a ti

Escribe, siguiendo el modelo de `concepto`, las propiedades `cantidad` y `categoria`:

| Propiedad     | Valor recibido        | Resultado                                                         |
| ------------- | --------------------- | ----------------------------------------------------------------- |
| `cantidad`  | `12.5`, `3`      | Se acepta                                                         |
| `cantidad`  | `0`, `-5`        | `ValueError`                                                    |
| `cantidad`  | `"diez"`, `None` | `ValueError`                                                    |
| `cantidad`  | `True`              | `ValueError` (pista: `isinstance(True, int)` es `True`) |
| `categoria` | `"comida"`          | Se acepta                                                         |
| `categoria` | `"  OCIO "`         | Se acepta y se guarda como `"ocio"`                            |
| `categoria` | `"banana"`          | `ValueError`                                                    |
| `categoria` | `25`                | `ValueError`                                                    |

**TipPistas**

- Para comprobar que es número: `isinstance(valor, (int, float))`.
- Para normalizar texto: `.strip().lower()`.
- Para comprobar que está en el conjunto válido: `valor not in CATEGORIAS_VALIDAS`.
- Recuerda: dentro del *setter* se asigna a `self._cantidad`, **no** a `self.cantidad` (recursión infinita).

### ✅ Punto de control

`uv run pytest` debe mostrar **todos los tests en verde**.

### 🧠 Reto

Escribe tú un test más: que un gasto con cantidad `0.01` **sí** se acepte (caso límite). ¿Pasa a la primera?

---

## Fase 2 · `Gasto` se comporta como un objeto de Python

**Objetivo:** que un gasto se pueda mostrar, comparar y ordenar.

### Paso 1. Los tests

Añade al final de `tests/test_gasto.py`:

```
def test_str_es_legible():
    assert str(Gasto("Café", 1.5, "comida")) == "Café: 1.50 € (comida)"


def test_repr_es_tecnico():
    assert repr(Gasto("Café", 1.5, "comida")) == "Gasto('Café', 1.5, 'comida')"


def test_gastos_con_mismos_datos_son_iguales():
    assert Gasto("Café", 1.5, "comida") == Gasto("Café", 1.5, "comida")


def test_gastos_con_distinta_cantidad_no_son_iguales():
    assert Gasto("Café", 1.5, "comida") != Gasto("Café", 2, "comida")


def test_gastos_iguales_no_se_duplican_en_un_set():
    assert len({Gasto("Café", 1.5, "comida"), Gasto("Café", 1.5, "comida")}) == 1


def test_gastos_se_ordenan_por_cantidad():
    gastos = [Gasto("A", 30), Gasto("B", 5), Gasto("C", 12)]

    assert [g.concepto for g in sorted(gastos)] == ["B", "C", "A"]
```

### Paso 2. El código

Dentro de la clase `Gasto`, añade:

```
    def __str__(self) -> str:
        return f"{self.concepto}: {self.cantidad:.2f} € ({self.categoria})"

    def __repr__(self) -> str:
        return f"Gasto({self.concepto!r}, {self.cantidad!r}, {self.categoria!r})"
```

Ahora **tú**, con lo visto en «Mi playlist»:

1. `__eq__`: dos gastos son iguales si coinciden concepto, cantidad y categoría. Recuerda `NotImplemented` si `otro` no es un `Gasto`.
2. `__hash__`: usa **los mismos tres campos** que `__eq__`.
3. `__lt__`: un gasto es «menor» que otro si su cantidad es menor.

### ✅ Punto de control

Todos los tests en verde. Prueba además en la consola:

```
from control_gastos.gasto import Gasto

g = Gasto("Café", 1.5, "comida")
print(g)
print([g])          # ¿qué método se usa dentro de una lista?
print(max([Gasto("A", 3), Gasto("B", 9)]))
```

### 🧠 Para pensar

- Quita `__hash__` y ejecuta los tests. ¿Cuál falla y con qué error?

## Ejecución de pruebas

Para comprobar el correcto funcionamiento de la clase `Gasto`, se ejecutan los tests en powershell:

```powershell
uv run pytest -k test_gasto.py
```

### Resultado

Todos los tests de test_gasto.py se han ejecutado correctamente:

```text
============================= test session starts =============================
platform win32 -- Python 3.14.0rc3, pytest-9.2.0, pluggy-1.7.0
rootdir: ...\control
collected 22 items

============================== 22 passed in 0.18s =============================
```

**Resultado final: 22 tests superados, sin errores.**

## Ejecución de pruebas sin __hash__

Para comprobar qué es lo que pasa cuando pones dos objectos café idénticos, se ejecuta los test en powershell:

```text
===================== FAILURES test_gastos_iguales_no_se_duplican_en_un_set ======================================
  def test_gastos_iguales_no_se_duplican_en_un_set():
>       assert len({Gasto("Café", 1.5, "comida"), Gasto("Café", 1.5, "comida")}) == 1
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: cannot use 'control_gastos.gasto.Gasto' as a set element (unhashable type: 'Gasto')

test_gasto.py:76: TypeError
==================================================== short test summary info ======================================
FAILED test_gasto.py::test_gastos_iguales_no_se_duplican_en_un_set - TypeError: cannot use 'control_gastos.gasto.Gasto' as a set element (unhashable type: 'Gasto')
=============================== 1 failed, 21 passed in 0.25s ======================================================
(control-gastos) PS C:\Users\AntonioSS\Desktop\Curso de Especializacion en Python\python\POO 2026-2027\control\control-gastos\tests>
```

**Ha fallado porque en python para poder settear un objeto tiene que ser hashable. Por lo tanto, los métodos mágicos __hash__ y __eq__ se utilizan para gestionar los elementos y evitar duplicados.**

- Dos cafés idénticos del mismo día son «iguales» según nuestro diseño. ¿Es razonable? ¿Qué campo añadirías para distinguirlos?

**El campo o la propiedad timestamp**

---

## Fase 3 · `ControlGastos` y el estado calculado

**Objetivo:** una clase que contiene gastos y calcula cosas a partir de ellos, sin que nadie pueda hacer trampas.# TODO 5: property de solo lectura 'excedido' (True si restante < 0)

    @property

    def excedido(self) -> bool:

        if self.restante < 0:

            excedido = True

        else:

            excedido = False

        return excedido

### Paso 1. Los tests

`tests/test_control.py`

```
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
```

**NoteNovedad:&#xA0;**`@pytest.fixture`

Una *fixture* es una función que **prepara** (el *Arrange*) un objeto y se lo entrega a los tests que lo piden como parámetro. Cada test recibe un `ControlGastos(100)` **nuevo**, así que no se contaminan entre sí.

### Paso 2. El esqueleto

`src/control_gastos/control.py`

```
from control_gastos.gasto import Gasto


class ControlGastos:
    def __init__(self, presupuesto: float) -> None:
        self.presupuesto = presupuesto
        self._gastos: list[Gasto] = []

    # TODO 1: property y setter de 'presupuesto' (número, no booleano, mayor que cero)

    # TODO 2: método 'añadir(gasto)': solo acepta objetos Gasto (si no, ValueError)

    # TODO 3: property de solo lectura 'total_gastado' (suma de las cantidades)

    # TODO 4: property de solo lectura 'restante' (presupuesto - total_gastado)

    # TODO 5: property de solo lectura 'excedido' (True si restante < 0)
```

### ✅ Punto de control

Todos los tests en verde.

### 🧠 Para pensar

- `total_gastado` y `restante` **no tienen setter**. ¿Qué regla del dominio protegen así?
  **Al no tener setter, evitamos que se puedan modificar manualmente los valores calculados, ya que deben depender del presupuesto y de los gastos registrados**
- La lista `_gastos` se llama con guion bajo. Escribe `control._gastos.append("basura")` en la consola. ¿Lo impide Python? ¿Qué nos dice eso de las convenciones?
  **El guion bajo indica que un atributo es de uso interno, pero Python no bloquea su acceso, es una convención de encapsulamiento que los programadores deben respetar**

**(control-gastos) PS C:\Users\AntonioSS\Desktop\Curso de Especializacion en Python\python\POO 2026-2027\control\control-gastos\src\control_gastos> uv run .\main.py
Café: 1.50 € (comida)
[Gasto('Café', 1.5, 'comida')]
B: 9.00 € (otros)
['basura']**

- **¿Por qué `restante` se calcula cada vez en vez de guardarse en un atributo?**

  ```python
  @property
  def restante(self) -> float:
      # Consultamos el presupuesto y el total gastado mediante sus propiedades.
      resultado = self.presupuesto - self.total_gastado
      return resultado

  La propiedad `restante` se calcula cada vez que se consulta porque depende del presupuesto y del total gastado, por  eso, devuelve un valor actualizado y evitamos almacenar datos.
  ```

---

## Fase 4 · `ControlGastos` también es «de Python»

**Objetivo:** consultas útiles y una colección que se comporta como las de Python.

### Paso 1. Los tests

Añade al final de `tests/test_control.py`:

```
def test_len_cuenta_los_gastos(control):
    assert len(control) == 0

    control.añadir(Gasto("Café", 2))

    assert len(control) == 1


def test_mayor_gasto(control):
    control.añadir(Gasto("Café", 2))
    control.añadir(Gasto("Cena", 40))
    control.añadir(Gasto("Cine", 10))

    assert control.mayor_gasto().concepto == "Cena"


def test_mayor_gasto_sin_gastos(control):
    assert control.mayor_gasto() is None


def test_gastos_por_categoria(control):
    control.añadir(Gasto("Pizza", 12, "comida"))
    control.añadir(Gasto("Super", 40, "comida"))
    control.añadir(Gasto("Cine", 10, "ocio"))

    assert control.gastos_por_categoria() == {"comida": 52, "ocio": 10}


def test_se_puede_recorrer_el_control(control):
    control.añadir(Gasto("Café", 2))
    control.añadir(Gasto("Cine", 10))

    assert [g.concepto for g in control] == ["Café", "Cine"]


def test_in_funciona_con_gastos_iguales(control):
    control.añadir(Gasto("Café", 2, "comida"))

    assert Gasto("Café", 2, "comida") in control
    assert Gasto("Té", 2, "comida") not in control


def test_str_resume_la_situacion(control):
    control.añadir(Gasto("Cena", 25))

    assert str(control) == "Presupuesto: 100.00 € | Gastado: 25.00 € | Restante: 75.00 €"
```

### Paso 2. El código

Implementa en `ControlGastos`:

| Elemento                   | Qué debe hacer                                           | Pista                                                    |
| -------------------------- | --------------------------------------------------------- | -------------------------------------------------------- |
| `__len__`                | Número de gastos                                         | `len(self._gastos)`                                    |
| `__iter__`               | Permite `for gasto in control`                         | `iter(self._gastos)`, no `return self._gastos`      |
| `__contains__`           | Permite `gasto in control`                             | Usará el `__eq__` de `Gasto`                     |
| `mayor_gasto()`          | El gasto de mayor cantidad, o `None` si no hay gastos | `max(self._gastos)` usa el `__lt__` de `Gasto` |
| `gastos_por_categoria()` | Diccionario `{categoria: total}`                       | Recorre los gastos y acumula con `.get(clave, 0)`     |
| `__str__`                | `Presupuesto: 100.00 € \\                                | Gastado: 25.00 € \\                                     |

### ✅ Punto de control

`uv run pytest` → todos en verde. Anota cuántos tests tienes: son **la prueba automática de todo lo que has construido**.

**(control-gastos) PS C:\Users\AntonioSS\Desktop\Curso de Especializacion en Python\python\POO 2026-2027\control\control-gastos\tests> uv run pytest test_control.py
============================= test session starts ================================================================
platform win32 -- Python 3.14.0rc3, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\AntonioSS\Desktop\Curso de Especializacion en Python\python\POO 2026-2027\control\control-gastos
configfile: pyproject.toml
collected 18 items                                                                                                                                                                        

test_control.py ..................                                                                                                                                                  [100%]

======================================== 18 passed in 0.18s ======================================================**

### 🧠 Para pensar

- `mayor_gasto()` es una sola línea gracias a `__lt__`. ¿Qué habría que escribir si `Gasto` no definiera `__lt__`?

    - **Habría que comparar los gastos utilizando directamente su propiedad cantidad, en lugar de comparar los objetos completos **
    ```python
        def mayor_gasto(self):
        # Queremos comprobar si hay elementos dentro de nuestra lista
        if not self._gastos:
            return None
        else:
            # Devolver el gasto de mayor cantidad
            return max(self._gastos)


- `__iter__` devuelve `iter(self._gastos)` en vez de la lista. ¿Qué ventaja tiene para el encapsulamiento?
    
    - **Que no llamas a una propiedad privada, se devuelve un iterador en lugar de exponer directamente la lista interna.**
    ```python
        # TODO 7: __iter__
        def __iter__(self):
            return iter(self._gastos)

---

## Fase 5 · Probamos la aplicación a mano

`src/control_gastos/main.py`

```
from control_gastos.control import ControlGastos
from control_gastos.gasto import Gasto


def main() -> None:
    control = ControlGastos(200)

    control.añadir(Gasto("Supermercado", 62.5, "comida"))
    control.añadir(Gasto("Abono de autobús", 30, "transporte"))
    control.añadir(Gasto("Cine", 9.5, "ocio"))
    control.añadir(Gasto("Pizza", 12, "comida"))

    print(control)
    print()

    print("Gastos ordenados de menor a mayor:")
    for gasto in sorted(control):
        print(f" - {gasto}")

    print()
    print(f"Mayor gasto: {control.mayor_gasto()}")
    print(f"Por categoría: {control.gastos_por_categoria()}")
    print(f"¿Presupuesto excedido? {control.excedido}")


if __name__ == "__main__":
    main()
```

Ejecuta con `uv run python -m control_gastos.main`. Resultado esperado:

```
Presupuesto: 200.00 € | Gastado: 114.00 € | Restante: 86.00 €

Gastos ordenados de menor a mayor:
 - Cine: 9.50 € (ocio)
 - Pizza: 12.00 € (comida)
 - Abono de autobús: 30.00 € (transporte)
 - Supermercado: 62.50 € (comida)

Mayor gasto: Supermercado: 62.50 € (comida)
Por categoría: {'comida': 74.5, 'transporte': 30, 'ocio': 9.5}
¿Presupuesto excedido? False
```

**Resultado real**
```python
(control-gastos) PS C:\Users\AntonioSS\Desktop\Curso de Especializacion en Python\python\POO 2026-2027\control\control-gastos\src\control_gastos> uv run .\main.py
Presupuesto: 200.00 € | Gastado: 114.00 € | Restante: 86.00 €

Gastos ordenados de menor a mayor:
 - Cine: 9.50 € (ocio)
 - Pizza: 12.00 € (comida)
 - Abono de autobús: 30.00 € (transporte)
 - Supermercado: 62.50 € (comida)

Mayor gasto: Supermercado: 62.50 € (comida)
Por categoría: {'comida': 74.5, 'transporte': 30, 'ocio': 9.5}
¿Presupuesto excedido? False

**Reto:** añade un gasto de `"Viaje"` por 150 € y vuelve a ejecutar. ¿Qué cambia? Después, intenta añadir un gasto con categoría `"banana"`. ¿Dónde salta el error y por qué ahí?

---

## 🚀 Ampliaciones

1. **Fecha:** añade `fecha` a `Gasto` (usa `datetime.date`, con valor por defecto `date.today()`) y un método `gastos_del_mes(mes, año)` en `ControlGastos`.
2. **Eliminar:** método `eliminar(gasto)` que lance `ValueError` si el gasto no está. Escribe antes los tests.
3. **Aviso:** property `porcentaje_usado` (0 a 100 o más) y que `__str__` añada `⚠️` cuando supere el 90 %.
4. **Menú interactivo** en `main.py`: bucle `while` con *1. Añadir gasto · 2. Ver resumen · 3. Salir*, capturando `ValueError` con `try/except` para mostrar el mensaje sin que el programa se rompa.
5. **Barra visual:** `__str__` con una barra de progreso del presupuesto (`██████░░░░ 60%`).
