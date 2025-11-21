# reportes.py
import csv
import os
import prestamos # Importamos el módulo de préstamos para acceder a los datos

def exportar_reporte_csv():
    """
    Genera un archivo CSV con los préstamos DEVUELTOS de un mes y año específicos.
    """
    print("\n--- Exportar Reporte de Préstamos ---")
    mes = input("Ingrese el mes (ej: 03 para Marzo): ").strip()
    anio = input("Ingrese el año (ej: 2024): ").strip()

    todos_prestamos = prestamos._leer_prestamos()
    # Filtramos por estado DEVUELTO, mes y año
    reporte_data = [
        p for p in todos_prestamos 
        if p['estado'] == 'DEVUELTO' and p['mes'] == mes and p['anio'] == anio
    ]

    if not reporte_data:
        print(f"📋 No hay datos DEVUELTOS para {mes}/{anio} para reportar.")
        return

    nombre_archivo = f"reporte_prestamos_{anio}_{mes}.csv"
    # Usamos los mismos campos del módulo prestamos
    campos_reporte = prestamos.CAMPOS_PRESTAMOS 

    try:
        with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as f:
            escritor = csv.DictWriter(f, fieldnames=campos_reporte)
            escritor.writeheader()
            escritor.writerows(reporte_data)
        print(f"✅ Reporte generado exitosamente en '{nombre_archivo}'.")
    except Exception as e:
        print(f"❌ Error al escribir el archivo de reporte: {e}")
