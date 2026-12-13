# Fase 3 · ControlGastos y el estado calculado
from control_gastos.gasto import Gasto

class ControlGastos:
    def __init__(self, presupuesto: float) -> None:
        # Acceso mediante la propiedad pública.
        self.presupuesto = presupuesto
        # Utilizamos una lista porque es dinámica, puedes añadir y quitar elementos durante la ejecución
        self._gastos: list[Gasto] = []

    # TODO 1: property y setter de 'presupuesto' (número, no booleano, mayor que cero)
    @property
    def presupuesto(self) -> float:
        return self._presupuesto
    
    @presupuesto.setter
    def presupuesto(self, nuevo_presupuesto: float) -> None:
        # Le digo que compruebe que si no es un número con decimales o entero que me casque el error, por lo que, ya le estoy diciendo que el string es un error
        if not isinstance(nuevo_presupuesto, (float, int)):
            raise ValueError("La cantidad debe ser un número")
        
        # Debe ser un número entero o decimal, por lo que le indicamos que compruebe que no entran booleanos
        if isinstance(nuevo_presupuesto, bool):
            raise ValueError("La cantidad debe ser un número")
        
        if not nuevo_presupuesto > 0:
            raise ValueError("La cantidad debe ser mayor que 0")

        # Fuera del setter: self.presupuesto para acceder mediante la propiedad.
        # Dentro del setter: self._presupuesto para almacenar el valor
        self._presupuesto = nuevo_presupuesto

    # TODO 2: método 'añadir(gasto)': solo acepta objetos Gasto (si no, ValueError)
    def añadir_gasto(self, nuevo_gasto):
        if not isinstance(nuevo_gasto, Gasto):
            raise ValueError("Solo se pueden añadir gastos")
        
        # Trabajas sobre la lista creada y le añades los gastos
        self._gastos.append(nuevo_gasto)
    
    # TODO 3: property de solo lectura 'total_gastado' (suma de las cantidades)
    @property
    def total_gastado(self) -> float:
        gastos_acumulados = 0
        for gastos_individual in self._gastos:
            # Aprovecho la propiedad definida en gasto.py, ya que utiliza @property para acceder al importe de cada gasto sin acceder directamente al atributo privado _cantidad.
            gastos_acumulados += gastos_individual.cantidad
        return gastos_acumulados

    # TODO 4: property de solo lectura 'restante' (presupuesto - total_gastado)
    @property
    def restante(self) -> float:
        # Desde otros métodos o propiedades para consultar el presupuesto mediante el getter.
        resultado = self.presupuesto - self.total_gastado
        return resultado
    
    # TODO 5: property de solo lectura 'excedido' (True si restante < 0)
    @property
    def excedido(self) -> bool:
        if self.restante < 0:
            excedido = True
        else:
            excedido = False
        return excedido
