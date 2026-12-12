from la_baraja.carta import Carta
import random


class Mazo:
    def __init__(self, nombre):
        
        self.nombre = nombre
        self._cartas = self._crearMazo()
             
    def _crearMazo(self):
        cartas = []
        for palo in Carta.PALOS_VALIDOS:
            for numero in range(1,13):
                carta = Carta (numero,palo)
                cartas.append(carta)
                
        return cartas
    
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, nombre):
        if not isinstance(nombre, str):
            raise ValueError("Debe ser una cadena de texto")
        self._nombre = nombre
    
                
    def robar(self):
        if len(self._cartas) == 0:
            raise ValueError("El mazo está vacío")
        
        return self._cartas.pop()
    
    
    ############### AMPLIACIONES ##########################
    def mezclar(self):
        random.shuffle(self._cartas)
    
    
    ############################# MÉTODOS MÁGICOS ##############################################
    # Concatenación
    def __str__(self):
        cadena = f"Mazo: {self.nombre}\n"
        for c in self._cartas:
            cadena = cadena + str(c)
            
        return cadena

    def __len__(self):
        return len(self._cartas)
        
    def __iter__(self):
        return iter(self._cartas)
    
    def __contains__(self, carta):
        return carta in self._cartas
    
    def __getitem__(self, position):
        return self._cartas[position]
    
    def __add__(self, other):
        nuevo_mazo = Mazo("Mazo combinados")
        nuevo_mazo._cartas = self._cartas + other._cartas
        return nuevo_mazo

    ############################# MÉTODOS MÁGICOS ##############################################


