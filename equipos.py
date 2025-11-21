# equipos.py
import csv
import os # El módulo os nos ayuda a verificar si un archivo existe
from datetime import datetime

ARCHIVO_EQUIPOS = 'equipos.csv'
# Definimos los campos que tendrá nuestro CSV de equipos
CAMPOS_EQUIPOS = ['equipo_id', 'nombre_equipo', 'categoria', 'estado_actual', 'fecha_registro', 'descripcion']

def _leer_equipos():
    """Función interna para leer todos los equipos del CSV como una lista de diccionarios."""
    if not os.path.exists(ARCHIVO_EQUIPOS):
        return []
    with open(ARCHIVO_EQUIPOS, mode='r', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def _guardar_equipos(equipos_data):
    """Función interna para guardar la lista completa de equipos en el CSV."""
    with open(ARCHIVO_EQUIPOS, mode='w', newline='', encoding='utf-8') as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS_EQUIPOS)
        escritor.writeheader()
        escritor.writerows(equipos_data)

def registrar_equipo():
    """Permite al administrador registrar un nuevo equipo (C de CRUD)."""
    print("\n--- Registro de Nuevo Equipo ---")
    equipo_id = input("Ingrese ID único del equipo (ej: LPT001): ").strip()
    nombre_equipo = input("Nombre del equipo: ").strip()
    categoria = input("Categoría (drones, laptops, etc.): ").strip()
    descripcion = input("Descripción (opcional): ").strip()
    
    # Validaciones básicas
    if not equipo_id or not nombre_equipo:
        print("❌ ID y nombre son obligatorios.")
        return

    equipos = _leer_equipos()
    # Verificamos si el ID ya existe
    if any(e['equipo_id'] == equipo_id for e in equipos):
        print(f"❌ Error: El ID {equipo_id} ya existe.")
        return

    nuevo_equipo = {
        'equipo_id': equipo_id,
        'nombre_equipo': nombre_equipo,
        'categoria': categoria,
        'estado_actual': 'DISPONIBLE', # Estado por defecto al registrar
        'fecha_registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'descripcion': descripcion
    }
    equipos.append(nuevo_equipo)
    _guardar_equipos(equipos)
    print(f"✅ Equipo '{nombre_equipo}' registrado exitosamente.")

def listar_equipos():
    """Muestra todos los equipos registrados (R de CRUD)."""
    print("\n--- Listado de Equipos ---")
    equipos = _leer_equipos()
    if not equipos:
        print("📋 No hay equipos registrados.")
        return

    for equipo in equipos:
        print(f"ID: {equipo['equipo_id']} | Nombre: {equipo['nombre_equipo']} | Categoría: {equipo['categoria']} | Estado: {equipo['estado_actual']}")

def consultar_equipo(equipo_id=None):
    """Busca y muestra detalles de un equipo específico."""
    if equipo_id is None:
        equipo_id = input("Ingrese el ID del equipo a consultar: ").strip()

    equipos = _leer_equipos()
    for equipo in equipos:
        if equipo['equipo_id'] == equipo_id:
            print(f"\n--- Detalles del Equipo ID: {equipo_id} ---")
            for key, value in equipo.items():
                print(f"{key.capitalize()}: {value}")
            return equipo # Retornamos el diccionario completo por si se necesita en otro módulo
    
    print(f"❌ Equipo con ID {equipo_id} no encontrado.")
    return None

def actualizar_estado_equipo(equipo_id, nuevo_estado):
    """
    Actualiza el estado de un equipo (U de CRUD). 
    Crucial para la gestión de préstamos.
    """
    equipos = _leer_equipos()
    encontrado = False
    for equipo in equipos:
        if equipo['equipo_id'] == equipo_id:
            equipo['estado_actual'] = nuevo_estado
            encontrado = True
            break
    
    if encontrado:
        _guardar_equipos(equipos)
        # print(f"🔄 Estado del equipo {equipo_id} actualizado a '{nuevo_estado}'.")
    else:
        print(f"❌ Error al actualizar estado: Equipo {equipo_id} no encontrado.")
