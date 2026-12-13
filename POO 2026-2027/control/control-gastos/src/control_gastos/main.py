from control_gastos.gasto import Gasto

g = Gasto("Café", 1.5, "comida")
print(g)
print([g])          # ¿qué método se usa dentro de una lista?
print(max([Gasto("A", 3), Gasto("B", 9)]))
