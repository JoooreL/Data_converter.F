import csv
import json
import os
import time

# 1. Función para GENERAR datos de prueba (Para que el script funcione solo)
def create_dummy_csv(filename):
    print(f"🔄 Generando archivo de prueba: {filename}...")
    headers = ['ID', 'Name', 'Email', 'Active', 'Role']
    data = [
        ['001', 'Juan Perez', 'JUAN.PEREZ@GMAIL.COM ', 'Yes', 'Admin'],
        ['002', 'Maria Salas', ' Maria.Salas@yahoo.com', 'Yes', 'User'],
        ['003', 'Carlos Ruiz', 'carlos.ruiz@hotmail.com', 'No', 'User'],
        ['004', 'Ana Blanco', 'ANA.BLANCO@GMAIL.COM', 'Yes', 'Manager']
    ]
    
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(data)
    
    time.sleep(1) # Simula un pequeño tiempo de proceso
    print("✅ Archivo CSV creado exitosamente.\n")

# 2. Función para CONVERTIR los datos (La lógica real del SIS)
def convert_client_data(csv_file_path, json_file_path):
    print("⚙️ Iniciando conversión de datos para Fuse Finance...")
    data = []
    
    try:
        with open(csv_file_path, mode='r', encoding='utf-8') as csv_file:
            csv_reader = csv.DictReader(csv_file)
            
            for row in csv_reader:
                # Lógica de Limpieza (Trimming y Lowercase)
                clean_email = row['Email'].strip().lower()
                
                # Transformación de datos
                user_record = {
                    "user_id": row['ID'],
                    "full_name": row['Name'].title(), # Pone Mayúscula Inicial
                    "email_normalized": clean_email,
                    "account_status": "active" if row['Active'] == 'Yes' else "suspended",
                    "system_role": row['Role'].lower()
                }
                data.append(user_record)
                print(f"   Processed: {user_record['full_name']}")
                time.sleep(0.5) # Pausa estética para que se vea el trabajo en la terminal
                
        # Guardar como JSON
        with open(json_file_path, mode='w', encoding='utf-8') as json_file:
            json.dump(data, json_file, indent=4)
            
        print(f"\n✅ EXITO: Se han migrado {len(data)} usuarios a '{json_file_path}'")
        print("📂 Puedes abrir el archivo .json para ver el resultado.")

    except Exception as e:
        print(f"❌ Error: {e}")

# Ejecución Principal
if __name__ == "__main__":
    csv_filename = 'clients_backup.csv'
    json_filename = 'fuse_import_data.json'
    
    # Paso 1: Crear datos falsos
    create_dummy_csv(csv_filename)
    
    # Paso 2: Convertirlos
    convert_client_data(csv_filename, json_filename)