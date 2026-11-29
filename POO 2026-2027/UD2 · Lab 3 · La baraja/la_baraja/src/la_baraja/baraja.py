#Clase Carta
class Carta:
    
    #Carta(valor, palo). El valor es un número de 1 a 12; si no, ValueError. (Usa property y setter, como ya sabes.)
    def __init__(self, valor, palo):
        self.valor = valor
        #Palos válidos: 'oros', 'copas', 'espadas', 'bastos'.
        self.palo =  palo
    
    ############ Validación del valor ################################
    @property
    def valor(self):
        return self._valor

    @valor.setter
    def valor(self, nuevo_valor):
        if not isinstance(nuevo_valor, int) or isinstance(nuevo_valor, bool):
            raise ValueError("El valor tiene que ser un número entero")

        if nuevo_valor < 1 or nuevo_valor > 12:
            raise ValueError("El valor debe estar entre 1 y 12")

        self._valor = nuevo_valor
    ############ Validación del valor ################################ 
    
    ############ Validación del palo ################################
    @property
    def palo(self):
            return self._palo
    
    @palo.setter
    def palo(self, nuevo_palo):
        palos_validos = ['oros', 'copas', 'espadas', 'bastos']
    
        if nuevo_palo not in palos_validos:
            raise ValueError("El palo no es válido")
    
        self._palo = nuevo_palo
    ############ Validación del palo ################################   
    
    # Representación para mostrar la carta ###  
    def __str__(self):
        return f'{self.valor} de {self.palo}'

    # Representación oficial del objeto ######
    def __repr__(self):
        return f'Carta({self.valor!r}, {self.palo!r})'

    # Dos cartas son iguales si tienen el mismo valor y el mismo palo
    def __eq__(self, otra):
        if not isinstance(otra, Carta):
            return NotImplemented
        return (self.valor, self.palo) == (otra.valor, otra.palo)

    # Permite utilizar cartas dentro de un set o como claves de diccionario    
    def __hash__(self):
        return hash((self.valor, self.palo))

    # Se ordenan por valor (__lt__).
    def __lt__(self, otra):
        return self.valor < otra.valor
############ Representación para mostrar la carta ###############

#Clase Mazo
class Mazo:
    
    #Mazo() se crea con las 48 cartas (4 palos × 12 valores).    
    def __init__(self):
        self._cartas = []
        
        palos = ['oros', 'copas', 'espadas', 'bastos']

        # Bucle recorrer el atributo palos
        for palo in palos:
            # Bucle recorrer los 12 valores
            for valor in range(1, 13):
                # Crear una Carta y añadirla al array cartas = []
                carta = Carta(valor, palo)
                self.añadir(carta)
    
    def añadir(self, carta):
        self._cartas.append(carta)
        
    
    #robar() quita y devuelve la última carta. Si el mazo está vacío, ValueError('El mazo está vacío').
    def robar(self):
        # Compruebo si está vacía
        if not self._cartas:
            raise ValueError("El mazo está vacío")
        # pop() permite quitar el último elemento de una lista
        # pop(0) quita el primer el elemento
        return self._cartas.pop()
    
    # Métodos mágicos
    #len(mazo), for carta in mazo y carta in mazo deben funcionar.
    def __len__(self):
        return len(self._cartas)

    def __iter__(self):
        return iter(self._cartas)

    def __contains__(self, carta):
        return carta in self._cartas



