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
    def añadir(self, nuevo_gasto):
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

# FASE 4 ControlGastos también es «de Python»

    # TODO 6: __len__
    def __len__(self):
        return len(self._gastos)
    
    # TODO 7: __iter__
    def __iter__(self):
        return iter(self._gastos)

    # TODO 8: __contains__
    def __contains__(self, gasto):
        return gasto in self._gastos
    
    # TODO 9: mayor_gasto()
    # En vez de volver a declararlo el método mágico, lo saco de gasto.py
        # def __lt__(self, otra):
        # return self.cantidad < otra.cantidad
    
    def mayor_gasto(self):
        # Queremos comprobar si hay elementos dentro de nuestra lista
        if not self._gastos:
            return None
        else:
            # Devolver el gasto de mayor cantidad
            return max(self._gastos)
            
    # TODO 10: gastos_por_categoria()
    def gastos_por_categoria(self):
        # Inicializo un diccionario vacio 
        totales = {}
        
        # Solo matizaría una cosa: el for no recorre el diccionario, sino la lista de gastos (self._gastos). Y con cada gasto va construyendo el diccionario totales
        for gastos_individual in self._gastos:
            # Aprovecho la propiedad definida en gasto.py, ya que utiliza @property para acceder al importe de cada gasto sin acceder directamente al atributo privado _cantidad.
            
            # Si la categoría ya existe en el diccionario, recupera su importe acumulado, si no existe, empieza desde la posición 0.
            cantidad_actual = totales.get(gastos_individual.categoria, 0)
            
            # Para guardar o actualizar el valor.
            totales[gastos_individual.categoria] = cantidad_actual + gastos_individual.cantidad
        return totales
        

    # TODO 11: __str__
    def __str__(self) -> str:
        return f"Presupuesto: {self.presupuesto:.2f} € | Gastado: {self.total_gastado:.2f} € | Restante: {self.restante:.2f} €"
        
    def __repr__(self) -> str:
        return f"Control({self.presupuesto!r}, {self.total_gastado!r}, {self.restante!r})"
    
