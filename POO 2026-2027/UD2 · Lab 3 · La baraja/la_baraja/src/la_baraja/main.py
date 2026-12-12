from la_baraja.carta import Carta
from la_baraja.mazo import Mazo

def main() -> None:
    b = Mazo("Baraja española")
    
    #print(b)
    
    '''carta_robada = b.robar()
    print(carta_robada)
    print(b)'''
    #print(".....")
    b.mezclar()
    #print(b)
    juego(b)
    
    # Unir dos mazos con el método __add__
    c = Mazo("Mazo Nuevo")
    union = b + c
    print(union)
    print(len(union)) 

############################################################ AMPLIACIONES ########################################################## 
#Un juego sencillo de «mayor o menor»: se roba una carta, el jugador apuesta si la siguiente es mayor o menor y se comparan con <.
# Le pongo por parámetros b = Mazo
def juego(b):
    carta_robada = b.robar()
    print(f"Esto es.. {carta_robada}")
    
    # Le pido al usuario que me diga si es mayor o menor
    print(b[-1])
    respuesta = input("Crees que es mayor (s)/(n)?")
    if respuesta == "s":
        if carta_robada.valor < b[-1].valor:
            print(f"Has acertado!!")
        else:
            print(f"No has acertado")
    else:
        if carta_robada.valor > b[-1].valor:
            print(f"Has acertado!!!")
        else:
            print("No has acertado")
    
        
