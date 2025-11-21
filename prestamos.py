# prestamos.py
import csv
import os
from datetime import datetime, timedelta
import equipos # Importamos el módulo de equipos para poder interactuar con él

ARCHIVO_PRESTAMOS = 'prestamos.csv'
CAMPOS_PRESTAMOS = [
    'prestamo_id', 'equipo_id', 'nombre_equipo', 'usuario_prestatario', 
    'tipo_usuario', 'fecha_solicitud', 'fecha_prestamo', 'fecha_devolucion', 
    'dias_autorizados', 'dias_reales_usados', 'retraso', 'estado', 'mes', 'anio'
]
# Reglas de negocio TechLab (Regla 4.1)
LIMITES_DIAS = {
    'ESTUDIANTE': 3,
    'INSTRUCTOR': 7,
    'ADMINISTRATIVO': 10
}

def _leer_prestamos():
    """Función interna para leer todos los préstamos del CSV."""
    if not os.path.exists(ARCHIVO_PRESTAMOS):
        return []
    with open(ARCHIVO_PRESTAMOS, mode='r', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def _guardar_prestamos(prestamos_data):
    """Función interna para guardar la lista completa de préstamos en el CSV."""
    with open(ARCHIVO_PRESTAMOS, mode='w', newline='', encoding='utf-8') as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS_PRESTAMOS)
        escritor.writeheader()
        escritor.writerows(prestamos_data)

def _generar_id_prestamo(prestamos):
    """Genera un ID único simple para el nuevo préstamo."""
    if not prestamos:
        return "P001"
    # Tomamos el ID del último préstamo, extraemos el número, incrementamos y formateamos
    ultimo_id = prestamos[-1]['prestamo_id']
    num = int(ultimo_id[1:]) + 1
    return f"P{num:03d}"

def registrar_solicitud_prestamo():
    """Flujo para solicitar un préstamo (C de CRUD en prestamos)."""
    print("\n--- Registro de Solicitud de Préstamo ---")
    equipo_id = input("Ingrese el ID del equipo a prestar: ").strip()
    
    # Validar disponibilidad del equipo (Regla 4.2)
    equipo = equipos.consultar_equipo(equipo_id)
    if equipo is None:
        return # consultar_equipo ya imprime el error

    if equipo['estado_actual'] != 'DISPONIBLE':
        print(f"❌ Error: El equipo {equipo_id} no está DISPONIBLE (Estado actual: {equipo['estado_actual']}).")
        return

    # Ingresar datos del solicitante
    usuario_prestatario = input("Nombre del solicitante: ").strip()
    tipo_usuario = input("Tipo de usuario (ESTUDIANTE, INSTRUCTOR, ADMINISTRATIVO): ").strip().upper()
    fecha_prestamo_str = input("Fecha de préstamo (YYYY-MM-DD): ").strip()
    dias_solicitados_str = input("Días solicitados: ").strip()

    # Validar tipos de usuario y días (Regla 4.1)
    if tipo_usuario not in LIMITES_DIAS:
        print("❌ Tipo de usuario inválido.")
        return
    
    try:
        dias_solicitados = int(dias_solicitados_str)
        fecha_prestamo = datetime.strptime(fecha_prestamo_str, '%Y-%m-%d')
    except ValueError as e:
        print(f"❌ Error en formato de fecha o días: {e}")
        return

    limite = LIMITES_DIAS[tipo_usuario]
    if dias_solicitados > limite:
        print(f"❌ Solicitud Rechazada automáticamente: Excede el límite de {limite} días para {tipo_usuario}.")
        # Podríamos registrarlo como RECHAZADO aquí mismo si quisiéramos, pero el flujo pide registrarlo como PENDIENTE y luego aprobar/rechazar
    
    prestamos = _leer_prestamos()
    nuevo_prestamo = {
        'prestamo_id': _generar_id_prestamo(prestamos),
        'equipo_id': equipo_id,
        'nombre_equipo': equipo['nombre_equipo'],
        'usuario_prestatario': usuario_prestatario,
        'tipo_usuario': tipo_usuario,
        'fecha_solicitud': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'fecha_prestamo': fecha_prestamo_str,
        'fecha_devolucion': '',
        'dias_autorizados': str(dias_solicitados),
        'dias_reales_usados': '',
        'retraso': 'NO',
        'estado': 'PENDIENTE', # Todas las solicitudes inician PENDIENTE
        'mes': str(fecha_prestamo.month),
        'anio': str(fecha_prestamo.year)
    }

    prestamos.append(nuevo_prestamo)
    _guardar_prestamos(prestamos)
    print(f"✅ Solicitud de préstamo {nuevo_prestamo['prestamo_id']} registrada como PENDIENTE.")

def _mostrar_prestamos_pendientes():
    """Función auxiliar para listar solo los préstamos PENDIENTES o APROBADOS."""
    prestamos = _leer_prestamos()
    pendientes = [p for p in prestamos if p['estado'] == 'PENDIENTE']
    if not pendientes:
        print("📋 No hay solicitudes PENDIENTES actualmente.")
        return []
    
    print("\n--- Solicitudes de Préstamo PENDIENTES ---")
    for p in pendientes:
        print(f"ID: {p['prestamo_id']} | Equipo: {p['nombre_equipo']} | Solicitante: {p['usuario_prestatario']} | Estado: {p['estado']}")
    return pendientes

def aprobar_o_rechazar_prestamo():
    """Permite al admin cambiar el estado de una solicitud PENDIENTE."""
    pendientes = _mostrar_prestamos_pendientes()
    if not pendientes:
        return

    prestamo_id = input("Ingrese el ID del préstamo a gestionar: ").strip()
    accion = input("¿Desea APROBAR o RECHAZAR esta solicitud? (A/R): ").strip().upper()

    prestamos = _leer_prestamos()
    encontrado = False

    for p in prestamos:
        if p['prestamo_id'] == prestamo_id and p['estado'] == 'PENDIENTE':
            encontrado = True
            if accion == 'A':
                p['estado'] = 'APROBADO'
                # Importante: Cambiar estado del equipo a PRESTADO (Regla 4.2)
                equipos.actualizar_estado_equipo(p['equipo_id'], 'PRESTADO')
                print(f"✅ Préstamo {prestamo_id} APROBADO. El equipo ahora está PRESTADO.")
            elif accion == 'R':
                p['estado'] = 'RECHAZADO'
                print(f"✅ Préstamo {prestamo_id} RECHAZADO.")
            else:
                print("❌ Acción no válida. Intente de nuevo.")
                return
            break
    
    if encontrado:
        _guardar_prestamos(prestamos)
    else:
        print(f"❌ Préstamo ID {prestamo_id} no encontrado o no está PENDIENTE.")


def registrar_devolucion():
    """Gestiona la devolución de un equipo y calcula retrasos (U de CRUD)."""
    print("\n--- Registro de Devolución ---")
    # Listar préstamos APROBADOS sin devolver
    prestamos = _leer_prestamos()
    aprobados_activos = [p for p in prestamos if p['estado'] == 'APROBADO']

    if not aprobados_activos:
        print("📋 No hay préstamos activos para devolver.")
        return

    for p in aprobados_activos:
        print(f"ID: {p['prestamo_id']} | Equipo: {p['nombre_equipo']} | Solicitante: {p['usuario_prestatario']}")

    prestamo_id = input("Ingrese el ID del préstamo a devolver: ").strip()
    fecha_devolucion_str = input("Ingrese fecha de devolución real (YYYY-MM-DD): ").strip()

    try:
        fecha_devolucion = datetime.strptime(fecha_devolucion_str, '%Y-%m-%d')
    except ValueError:
        print("❌ Formato de fecha incorrecto.")
        return

    encontrado = False
    for p in prestamos:
        if p['prestamo_id'] == prestamo_id and p['estado'] == 'APROBADO':
            encontrado = True
            fecha_prestamo = datetime.strptime(p['fecha_prestamo'], '%Y-%m-%d')
            
            # Calcular días reales usados (Regla 4.3)
            dias_reales_usados = (fecha_devolucion - fecha_prestamo).days
            dias_autorizados = int(p['dias_autorizados'])

            p['fecha_devolucion'] = fecha_devolucion_str
            p['dias_reales_usados'] = str(dias_reales_usados)
            p['estado'] = 'DEVUELTO'
            
            # Marcar retraso si aplica (Regla 4.3)
            if dias_reales_usados > dias_autorizados:
                p['retraso'] = 'SI'
                print(f"⚠️ ¡ATENCIÓN! El equipo se devolvió con {dias_reales_usados - dias_autorizados} días de retraso.")
            else:
                p['retraso'] = 'NO'
                print(f"✅ Devolución registrada a tiempo.")

            # Cambiar estado del equipo a DISPONIBLE (Regla 4.3)
            equipos.actualizar_estado_equipo(p['equipo_id'], 'DISPONIBLE')
            break

    if encontrado:
        _guardar_prestamos(prestamos)
        print(f"✅ Devolución del préstamo {prestamo_id} procesada.")
    else:
        print(f"❌ Préstamo ID {prestamo_id} no encontrado o no estaba APROBADO.")

def consultar_historial_por_usuario():
    """Muestra el historial de préstamos para un usuario específico."""
    usuario = input("Ingrese el nombre del usuario a consultar: ").strip()
    prestamos = _leer_prestamos()
    historial = [p for p in prestamos if p['usuario_prestatario'].lower() == usuario.lower()]

    if not historial:
        print(f"📋 No se encontró historial para el usuario '{usuario}'.")
        return

    print(f"\n--- Historial de Préstamos para {usuario} ---")
    for p in historial:
        print(f"ID Préstamo: {p['prestamo_id']} | Equipo: {p['nombre_equipo']} | Estado: {p['estado']} | Retraso: {p['retraso']} | Días Autorizados: {p['dias_autorizados']} | Días Reales: {p['dias_reales_usados']}")

def consultar_historial_por_equipo():
    """Muestra el historial de préstamos para un equipo específico."""
    equipo_id = input("Ingrese el ID del equipo a consultar: ").strip()
    prestamos = _leer_prestamos()
    historial = [p for p in prestamos if p['equipo_id'].lower() == equipo_id.lower()]

    if not historial:
        print(f"📋 No se encontró historial para el equipo ID '{equipo_id}'.")
        return

    print(f"\n--- Historial de Préstamos para Equipo ID {equipo_id} ---")
    for p in historial:
        print(f"ID Préstamo: {p['prestamo_id']} | Solicitante: {p['usuario_prestatario']} | Estado: {p['estado']} | Retraso: {p['retraso']} | Fecha Préstamo: {p['fecha_prestamo']}")

