class Carta:
    
    # Es una tupla con valores que no se modifica,  por eso es una constante, las tuplas van en (), los arrays así []
    PALOS_VALIDOS = ('oros', 'copas', 'espadas', 'bastos')
    
    def __init__(self, valor, palo):
        self.valor = valor
        self.palo = palo
        
    @property
    def valor(self):
        return self._valor
    
    @valor.setter
    def valor(self, nuevo_valor):
        if not isinstance(nuevo_valor, int) or isinstance(nuevo_valor, bool):
            raise ValueError("El valor debe ser numérico.")
        
        if nuevo_valor < 1 or nuevo_valor > 12:
            raise ValueError("Debe ser un valor entre 1 y 12")
        
        self._valor = nuevo_valor
        
        
    @property 
    def palo(self):
        return self._palo
    
    @palo.setter
    def palo(self, nuevo_palo):
        if not isinstance(nuevo_palo, str):
            raise ValueError("Palo debe ser una cadena de texto")
        
        if nuevo_palo not in self.PALOS_VALIDOS:
            raise ValueError("Palos válidos: oros, copas, espadas, bastos")
        
        self._palo = nuevo_palo
        
    
    def __str__(self):
        return f"{self.valor} de {self.palo}"
    
    
    def __repr__(self):
        return f"Carta({self.valor!r}, {self.palo!r})"
    
    def __eq__(self, otra):
        if not isinstance(otra, Carta):
            return NotImplemented
        return (self.valor, self.palo) == (otra.valor, otra.palo)
        
    def __hash__(self):
        return hash((self.valor, self.palo))
    
    
    def __lt__(self, otra):
        return self.valor < otra.valor 