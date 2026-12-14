# from control_gastos.gasto import Gasto
# from control_gastos.control import ControlGastos

# g = Gasto("Café", 1.5, "comida")
# print(g)
# print([g])          # ¿qué método se usa dentro de una lista?
# print(max([Gasto("A", 3), Gasto("B", 9)]))

# #### 🧠 Para pensar, La lista `_gastos` se llama con guion bajo. Escribe `control._gastos.append("basura")` en la consola. ¿Lo impide Python? ¿Qué nos dice eso de las convenciones?
# control = ControlGastos(100)
# control._gastos.append("basura")
# print(control._gastos)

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