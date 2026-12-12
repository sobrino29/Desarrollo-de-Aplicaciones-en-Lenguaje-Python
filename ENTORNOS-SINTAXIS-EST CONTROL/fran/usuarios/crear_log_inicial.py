'''
Crear log inicial

'''
########################################################## LIBRERÍAS IMPORTADAS #####################################################
# Librería propia de python para rutas
from pathlib import Path

# Librerías para zonas horarias y fechas
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo
########################################################## LIBRERÍAS IMPORTADAS #####################################################

########################################################## VARIABLES GLOBALES #######################################################
# Esta variable lo que hace es que el estado del usuario inicialmente es False para que tenga que acceder con sus credenciales
usuario_logueado = False
########################################################## VARIABLES GLOBALES #######################################################


######################################################### OPERACIONES CON FICHERO LOG ###############################################
# CREAR FICHERO LOG
def crear_log():
    ruta_log = Path('log_de_aplicacion.log')
    
    # Compruebo que exista el fichero log, si no existe lo crea
    if not ruta_log.exists():
        with open (ruta_log, 'a', encoding='UTF-8') as fichero:
            pass
    return ruta_log

# ESCRIBIR FICHERO LOG
def escribir_log(mensaje):
    
    # Con el return de la función crear_log llamo a ruta_log
    ruta_log = crear_log()
    
    with open (ruta_log, 'a',encoding='UTF-8') as fichero:
        fichero.write(f"{mensaje}\n")
######################################################### OPERACIONES CON FICHERO LOG ###############################################

######################################################### OPERACIONES CON FICHERO USUARIOS ##########################################
# CREAR FICHERO USUARIOS.TXT
def crear_ficherousuarios():
    ruta_ficherousuarios = Path('./usuarios/usuarios.txt')
    
    # Compruebo que exista el fichero de usuarios, si no existe lo crea
    if not ruta_ficherousuarios.exists():
        with open (ruta_ficherousuarios, 'a', encoding='UTF-8') as fichero_usuarios:
            pass
    return ruta_ficherousuarios

# ESCRIBIR FICHERO USUARIOS.TXT
def escribir_ficherousuarios(mensaje_ficherousuarios):
    
    # Con el return de la función crear_log llamo a ruta_log
    ruta_ficherousuarios = crear_ficherousuarios()
    
    with open (ruta_ficherousuarios, 'a', encoding='UTF-8') as fichero_usuarios:
        fichero_usuarios.write(f"{mensaje_ficherousuarios}\n")

######################################################### OPERACIONES CON FICHERO USUARIOS ##########################################

######################################################### OPERACIONES CON CARPETAS Y DIRECTORIOS #####################################

# RUTA DEL DIRECTORIO HOME DEL USUARIO
def crear_carpeta(user):

    ruta = Path('usuarios') / user / 'datos_personales' / 'datos.txt'

    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.touch(exist_ok=True)
    
    with open(ruta, 'a', encoding='UTF-8') as fichero:
        fichero.write(f'Fichero personal del usuario: {user}\n')
    
    escribir_log(f'{datetime.now(timezone.utc).isoformat()} El directorio personal /home/{user} ha sido creado correctamente')

######################################################### OPERACIONES CON CARPETAS Y DIRECTORIOS #####################################

####################################################### LOGIN USUARIO ###############################################################

# Como en la función login y en registro piden usuario y contraseña he decidido sacarlo en una función a parte para ahorrar código
def pedir_credenciales():
    user = input('Introduce usuario:')
    pss = input('Introduce password:')
    return user, pss

def login():
    
    ########################################################## LLAMADA A VARIABLES GLOBALES ##################################################
    global usuario_logueado
    ########################################################## LLAMADA A VARIABLES GLOBALES ##################################################
    
    
    ######################################################### Llamada a funciones ############################################################
    # Llamada a función pedir_credenciales
    user, pss = pedir_credenciales()
    
    # Llamada a función crear_ficherousuarios
    ruta_ficherousuarios = crear_ficherousuarios()
    ######################################################### Llamada a funciones ############################################################
    
    with open (ruta_ficherousuarios, 'r', encoding='UTF-8') as fichero:
            #fichero.seek(0)
            lineas = fichero.readlines()
            for linea in lineas:
                # Con esto logramos que suprima el \n
                usuario, password = linea.strip().split(';')
            
                # Parte de usuario
                if usuario == user and password == pss:
                    print("Login correcto")
                    # Fecha formato humano
                    # escribir_log(f'{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} El usuario {usuario} se ha logueado correctamente')
                    
                    # Fecha formato ISO
                    escribir_log(f'{datetime.now(timezone.utc).isoformat()} El usuario {usuario} se ha logueado correctamente')
                    usuario_logueado = True
            if not usuario_logueado:
                print('Login incorrecto')
                escribir_log(f'{datetime.now(timezone.utc).isoformat()} Se ha producido un fallo de autentificación')
####################################################### LOGIN USUARIO ###############################################################

def registro():
    
    usuario_existe = False
    ################################################### ADD USUARIO #################################################################
    
    ######################################################### Llamada a funciones ############################################################
    # Llamada a función pedir_credenciales
    user, pss = pedir_credenciales()
    
    # Llamada a función crear_ficherousuarios
    ruta_ficherousuarios = crear_ficherousuarios()
    ######################################################### Llamada a funciones ############################################################
    
    
    # Que lea el fichero usuarios.txt
    with open (ruta_ficherousuarios, 'r', encoding='UTF-8') as fichero:
            #fichero.seek(0)
            lineas = fichero.readlines()
            for linea in lineas:
                usuario, password= linea.split(';')

                # Que revise que no esté añadido el usuario al fichero usuarios.txt
                if usuario == user: 
                    print(f'El usuario está creado')
                    usuario_existe = True


    # Que si no está añadido el usuario, entonces lo añada
    if usuario_existe:
        print('El usuario ya está creado')
        escribir_log(f'{datetime.now(timezone.utc).isoformat()} El usuario {user} ya está creado')
        
    else:    
        # Guardar usuario y contraseña
        escribir_ficherousuarios(f'{user};{pss}')

        print('Usuario registrado correctamente')
        crear_carpeta(user)

        escribir_log(
            f'{datetime.now(timezone.utc).isoformat()} '
            f'Usuario {user} registrado correctamente'
        )
    
###################################################### MENÚ CONSOLA #################################################################
def menu():
    print('1. LOGIN')
    print('2. REGISTRO')
    
    opc = int(input("DIME QUE QUIERES HACER:"))
    
    if opc == 1:
        login()
    elif opc == 2:
        registro()

################################ bloque principal de ejecución del programa ##########################################################
if __name__ == '__main__':
    
    # Con esta función crear_log() en el constructor lo que hago es generar el fichero cada vez que lo ejecuto
    crear_log()
    crear_ficherousuarios()
    menu()
###################################################### MENÚ CONSOLA #################################################################