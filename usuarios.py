# usuarios.py
import csv
import sys # El módulo sys nos permite interactuar con el sistema (ej. salir del programa)

# Definimos la ruta de nuestro archivo de usuarios
ARCHIVO_USUARIOS = 'usuarios.csv'

def validar_credenciales(usuario_ingresado, contrasena_ingresada):
    """
    Valida si el usuario y contraseña ingresados coinciden con los del archivo CSV.
    Retorna True si es válido, False en caso contrario.
    """
    try:
        with open(ARCHIVO_USUARIOS, mode='r', encoding='utf-8') as archivo:
            # Usamos DictReader para leer cada línea como un diccionario (clave:valor)
            lector_csv = csv.DictReader(archivo)
            for fila in lector_csv:
                # Comparamos las credenciales ingresadas con las del archivo
                if fila['usuario'] == usuario_ingresado and fila['contrasena'] == contrasena_ingresada and fila['rol'] == 'ADMIN':
                    return True
        # Si terminamos de leer el archivo sin encontrar una coincidencia
        return False
    except FileNotFoundError:
        # Manejamos el error si el archivo usuarios.csv no existe
        print(f"Error grave: No se encontró el archivo {ARCHIVO_USUARIOS}.")
        sys.exit(1) # Salimos del programa con un código de error

def iniciar_sesion():
    """
    Gestiona el flujo de inicio de sesión con 3 intentos máximos.
    """
    intentos = 0
    MAX_INTENTOS = 3

    while intentos < MAX_INTENTOS:
        print("-" * 30)
        print("💻 TechLab Inventory Console - Login")
        print("-" * 30)
        usuario = input("Ingrese su usuario: ")
        contrasena = input("Ingrese su contraseña: ")

        if validar_credenciales(usuario, contrasena):
            print(f"\n🎉 ¡Bienvenido, {usuario}! Sesión iniciada correctamente.")
            return True # Login exitoso
        else:
            intentos += 1
            intentos_restantes = MAX_INTENTOS - intentos
            print(f"\n❌ Error de credenciales. Intento {intentos}/{MAX_INTENTOS}.")
            if intentos_restantes > 0:
                print(f"Le quedan {intentos_restantes} intentos.")
            
    # Si el bucle termina, significa que se agotaron los intentos
    print("\n🚫 Número máximo de intentos alcanzado. Cerrando programa.")
    sys.exit(1) # Forzamos la salida del programa
