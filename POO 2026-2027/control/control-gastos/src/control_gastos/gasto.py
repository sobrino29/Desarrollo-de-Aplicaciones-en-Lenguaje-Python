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
    
    # CANTIDAD
    @property
    def cantidad(self) -> float:
        return self._cantidad
    
    @cantidad.setter
    def cantidad(self, nuevo_cantidad: float) -> None:
        # Paso 3: Escribe, siguiendo el modelo de concepto, las propiedades cantidad y categoria.
        # Le digo que compruebe que si no es un número con decimmales o entero que me casque el error, por lo que, ya le estoy diciendo que el string es un error
        if not isinstance(nuevo_cantidad, (float, int)):
            raise ValueError("La cantidad debe ser un número")
        
        # Debe ser un número entero o decimal, por lo que le indicamos que compruebe que no entran booleanos
        if isinstance(nuevo_cantidad, bool):
            raise ValueError("La cantidad debe ser un número")
        
        if not nuevo_cantidad > 0:
            raise ValueError("La cantidad debe ser mayor que 0")

        self._cantidad = nuevo_cantidad
    
    # CATEGORIA
    @property
    def categoria(self) -> str:
        return self._categoria
    
    @categoria.setter
    def categoria(self, nuevo_categoria: str) -> None:
        if not isinstance(nuevo_categoria, str):
            raise ValueError("El nombre debe ser una cadena de texto")
        
        # No puede estar vacío ni contener únicamente espacios.
        if not nuevo_categoria.strip().lower():
            raise ValueError("El nombre no puede estar vacío")
        
        # Podría crear una variable, que contenga ya normalizado sin espacios y en minusculas
        nuevo_categoria_normalizado = nuevo_categoria.strip().lower()
        
        # Solo te falta una validación: comprobar que la categoría normalizada pertenece a CATEGORIAS_VALIDAS
        if nuevo_categoria_normalizado not in CATEGORIAS_VALIDAS:
            raise ValueError("La categoría no es válida")

        # Lo convierte en minusculas y quita los espacios
        self._categoria = nuevo_categoria.strip().lower()

#################################################### MÉTODOS MÁGICOS #########################################################
# Paso 2. El código
    def __str__(self) -> str:
        return f"{self.concepto}: {self.cantidad:.2f} € ({self.categoria})"

    def __repr__(self) -> str:
        return f"Gasto({self.concepto!r}, {self.cantidad!r}, {self.categoria!r})"
    
#################################################### AHORA TÚ, CON LO VISTO EN MI PLAYLIST ##################################
# __eq__: dos gastos son iguales si coinciden concepto, cantidad y categoría. Recuerda NotImplemented si otro no es un Gasto.
    def __eq__(self, otra):
        if not isinstance(otra, Gasto):
            return NotImplemented
        return (self.concepto, self.cantidad, self.categoria) == (otra.concepto, otra.cantidad, otra.categoria)

# __hash__: usa los mismos tres campos que __eq__.
    def __hash__(self):
        return hash((self.concepto, self.cantidad, self.categoria))

# __lt__: un gasto es «menor» que otro si su cantidad es menor.
    def __lt__(self, otra):
        return self.cantidad < otra.cantidad
#################################################### MÉTODOS MÁGICOS #########################################################