dispositivos = []

import pandas as pd
import csv
#Este rograma guarda los datos y los guarda en el csv.

while True:
    dispositivo_id = input("Ingrese el ID del dispositivo: ")
    try:
        dispositivo_id = int(dispositivo_id)
    except ValueError:
        print("Error: El ID del dispositivo debe ser un número entero. Por favor, intente de nuevo.")
        continue

    id_existe = False
    for dispositivo in dispositivos:
        if dispositivo['ID'] == dispositivo_id:
            id_existe = True
            break

    if id_existe:
        print("Error: Ya existe un dispositivo con este ID. Por favor, ingrese un ID único.")
        continue

    nombre_dispositivo = input("Ingrese el nombre del dispositivo: ")
    tipo_equipo = input("Ingrese el tipo de equipo: ")

    while True:
        valor_calibracion_str = input("Ingrese el valor de calibración: ")
        try:
            valor_calibracion = float(valor_calibracion_str)
            break
        except ValueError:
            print("Error: El valor de calibración debe ser un número. Por favor, intente de nuevo.")

    while True:
        fecha_mantenimiento_str = input("Ingrese la fecha de mantenimiento (YYYY-MM-DD): ")
        try:
            fecha_mantenimiento = pd.to_datetime(fecha_mantenimiento_str).strftime('%Y-%m-%d')
            break
        except ValueError:
            print("Error: El formato de la fecha de mantenimiento debe ser YYYY-MM-DD. Por favor, intente de nuevo.")


    nuevo_dispositivo = {
        'ID': dispositivo_id,
        'Nombre': nombre_dispositivo,
        'Tipo de equipo': tipo_equipo,
        'valor de calibración': valor_calibracion,
        'fecha de mantenimiento': fecha_mantenimiento
    }

    dispositivos.append(nuevo_dispositivo)
    print("Dispositivo agregado exitosamente.")

    agregar_otro = input("¿Desea agregar otro dispositivo? (s/n): ")
    if agregar_otro.lower() != 's':
        break

archivo = 'dispositivos.csv'
campos = ['ID', 'Nombre', 'Tipo de equipo', 'valor de calibración', 'fecha de mantenimiento']

with open(archivo, 'w', newline='') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=campos)

    writer.writeheader()
    for dispositivo in dispositivos:
        writer.writerow(dispositivo)

print(f"Datos guardados en {archivo}")


df = pd.read_csv('dispositivos.csv')
print("Datos de los dispositivos:")
for index, row in df.iterrows():
    print(f"ID: {row['ID']}")
    print(f"Nombre: {row['Nombre']}")
    print(f"Tipo de equipo: {row['Tipo de equipo']}")
    print(f"Valor de calibración: {row['valor de calibración']}")
    print(f"Fecha de mantenimiento: {row['fecha de mantenimiento']}")
    print("-" * 20) 


 #busqueda por ID
    df = pd.read_csv('dispositivos.csv')

    while True:
        id_buscar = input("Ingrese el ID del dispositivo que desea buscar: ")
        try:
            id_buscar = int(id_buscar)
            break
        except ValueError:
            print("Error: El ID debe ser un número entero. Intente de nuevo.")


    dispositivo_encontrado = df[df['ID'] == id_buscar]

    if not dispositivo_encontrado.empty:
        print("\nDispositivo encontrado:")
        for index, row in dispositivo_encontrado.iterrows():
            print(f"ID: {row['ID']}")
            print(f"Nombre: {row['Nombre']}")
            print(f"Tipo de equipo: {row['Tipo de equipo']}")
            print(f"Valor de calibración: {row['valor de calibración']}")
            print(f"Fecha de mantenimiento: {row['fecha de mantenimiento']}")
    else:
        print(f"No se encontró ningún dispositivo con el ID {id_buscar}.")
#----------------------------------

df = pd.read_csv('dispositivos.csv')
display(df.head())

#busqueda indexada
#------------------------------------

#para recorrer la busqueda solo por tipo de dispositivo
indice_tipo_equipo = {}

for index, row in df.iterrows():
    tipo_equipo = row['Tipo de equipo']
    if tipo_equipo not in indice_tipo_equipo:
        indice_tipo_equipo[tipo_equipo] = []
    indice_tipo_equipo[tipo_equipo].append(row.to_dict())

print("Índice por tipo de equipo:")
for tipo, dispositivos_lista in indice_tipo_equipo.items():
    print(f"Tipo: {tipo}")
    for dispositivo in dispositivos_lista:
        print(f"  - {dispositivo}")

def buscar_por_tipo_equipo(tipo_equipo, indice):
    if tipo_equipo in indice:
        return indice[tipo_equipo]
    else:
        return []

#imprimir segun el tipo de dispositivo
tipo_a_buscar = input("Ingrese el tipo de equipo a buscar: ")
dispositivos_encontrados = buscar_por_tipo_equipo(tipo_a_buscar, indice_tipo_equipo)

if dispositivos_encontrados:
    print(f"\nDispositivos encontrados del tipo '{tipo_a_buscar}':")
    for dispositivo in dispositivos_encontrados:
        print(f"  ID: {dispositivo['ID']}")
        print(f"  Nombre: {dispositivo['Nombre']}")
        print(f"  Tipo de equipo: {dispositivo['Tipo de equipo']}")
        print(f"  Valor de calibración: {dispositivo['valor de calibración']}")
        print(f"  Fecha de mantenimiento: {dispositivo['fecha de mantenimiento']}")
else:
    print(f"\nNo se encontraron dispositivos del tipo '{tipo_a_buscar}'.")


