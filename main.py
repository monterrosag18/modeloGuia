# main.py
import usuarios
import equipos
import prestamos
import reportes
import sys

def menu_principal():
    """Muestra el menú principal de la aplicación."""
    while True:
        print("\n" + "=" * 40)
        print("🔧 Menú Principal TechLab Inventory Console 🔧")
        print("=" * 40)
        print("1. Gestión de Equipos")
        print("2. Gestión de Préstamos")
        print("3. Consultar Historiales")
        print("4. Exportar Reporte CSV")
        print("5. Salir")
        print("=" * 40)
        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            menu_equipos()
        elif opcion == '2':
            menu_prestamos()
        elif opcion == '3':
            menu_historiales()
        elif opcion == '4':
            reportes.exportar_reporte_csv()
        elif opcion == '5':
            print("👋 Gracias por usar TechLab Inventory. ¡Hasta pronto!")
            sys.exit(0)
        else:
            print("❌ Opción no válida. Intente de nuevo.")

def menu_equipos():
    """Submenú para la gestión de equipos."""
    while True:
        print("\n--- Gestión de Equipos ---")
        print("1. Registrar nuevo equipo")
        print("2. Listar todos los equipos")
        print("3. Consultar equipo específico por ID")
        print("4. Volver al menú principal")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            equipos.registrar_equipo()
        elif opcion == '2':
            equipos.listar_equipos()
        elif opcion == '3':
            equipos.consultar_equipo()
        elif opcion == '4':
            break
        else:
            print("❌ Opción no válida.")

def menu_prestamos():
    """Submenú para la gestión de préstamos."""
    while True:
        print("\n--- Gestión de Préstamos ---")
        print("1. Registrar solicitud de préstamo")
        print("2. Aprobar o rechazar solicitud PENDIENTE")
        print("3. Registrar devolución de equipo")
        print("4. Volver al menú principal")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            prestamos.registrar_solicitud_prestamo()
        elif opcion == '2':
            prestamos.aprobar_o_rechazar_prestamo()
        elif opcion == '3':
            prestamos.registrar_devolucion()
        elif opcion == '4':
            break
        else:
            print("❌ Opción no válida.")

def menu_historiales():
    """Submenú para la consulta de historiales."""
    while True:
        print("\n--- Consulta de Historiales ---")
        print("1. Historial por usuario")
        print("2. Historial por equipo")
        print("3. Volver al menú principal")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            prestamos.consultar_historial_por_usuario()
        elif opcion == '2':
            prestamos.consultar_historial_por_equipo()
        elif opcion == '3':
            break
        else:
            print("❌ Opción no válida.")

# El punto de entrada principal del programa
if __name__ == "__main__":
    # Primero, intentamos iniciar sesión
    if usuarios.iniciar_sesion():
        # Si el login es exitoso, mostramos el menú principal
        menu_principal()
