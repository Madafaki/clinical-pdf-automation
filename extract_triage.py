import pdfplumber
import re
import os
import pandas as pd

# Carpetas
input_folder = "input_pdfs"
output_file = "output_data/Triaje_Clinico_V2.xlsx"

datos_pacientes = []

print("--- Iniciando Análisis de Documentos Médicos  ---")

if not os.path.exists(input_folder):
    print(f" Error: No existe la carpeta '{input_folder}'. Corre el generador primero.")
    exit()

# 1. BARRIDO DE ARCHIVOS
archivos = [f for f in os.listdir(input_folder) if f.endswith(".pdf")]
print(f" Se encontraron {len(archivos)} expedientes para procesar...")

for filename in archivos:
    filepath = os.path.join(input_folder, filename)
    
    try:
        with pdfplumber.open(filepath) as pdf:
            first_page = pdf.pages[0]
            text = first_page.extract_text()
            
            # --- LÓGICA DE CLASIFICACIÓN ---
            
            # CASO A: Es un Formulario de Admisión
            if "HOJA DE ADMISIÓN" in text:
                # print(f" Procesando Admisión: {filename}")
                
                # BUSQUEDA Regex
                
                id_match = re.search(r"ID Paciente:\s*(\w+)", text)
                nombre_match = re.search(r"Nombre:\s*(.+)", text)
                edad_match = re.search(r"Edad:\s*(\d+)", text)
                motivo_match = re.search(r"MOTIVO DE CONSULTA\s+(.+)", text) 

                if id_match:
                    datos_pacientes.append({
                        "Tipo": "Admisión",
                        "ID": id_match.group(1),
                        "Nombre": nombre_match.group(1) if nombre_match else "Desconocido",
                        "Edad": int(edad_match.group(1)) if edad_match else 0,
                        "Motivo": motivo_match.group(1) if motivo_match else "No especificado",
                        "Estado": "Pendiente de Signos"
                    })

            # CASO B: Es un Reporte de Signos Vitales
            elif "SIGNOS VITALES" in text:
                # print(f" Procesando Vitales: {filename}")
                
                id_match = re.search(r"\(ID: (\w+)\)", text)
                
                # Regex 
                temp_match = re.search(r"Temperatura Corporal\s+(\d+\.\d+)", text)
                bp_match = re.search(r"Presión Arterial \(BP\)\s+(\d+)/(\d+)", text)
                spo2_match = re.search(r"Saturación de Oxígeno \(SpO2\)\s+(\d+)", text)
                
                if id_match and bp_match:
                    pid = id_match.group(1)
                    temp = float(temp_match.group(1)) if temp_match else 0.0
                    sistolica = int(bp_match.group(1))
                    diastolica = int(bp_match.group(2))
                    spo2 = int(spo2_match.group(1)) if spo2_match else 0
                    
                    # LÓGICA DE EVALUACIÓN
                    estado = "ESTABLE"
                    alertas = []
                    
                    if temp > 37.5:
                        estado = "ALERTA"
                        alertas.append("FIEBRE")
                    if sistolica > 140:
                        estado = "ALERTA"
                        alertas.append("HIPERTENSIÓN")
                    if spo2 < 92:
                        estado = "ALERTA"
                        alertas.append("HIPOXIA")
                        
                    datos_pacientes.append({
                        "Tipo": "Signos Vitales",
                        "ID": pid,
                        "Temp (C)": temp,
                        "BP Sistolica": sistolica,
                        "BP Diastolica": diastolica,
                        "SpO2 (%)": spo2,
                        "Estado": estado,
                        "Detalle Alerta": ", ".join(alertas) if alertas else "Normal"
                    })
    except Exception as e:
        print(f" Error leyendo {filename}: {e}")

# 2.  Limpieza de datos 
if datos_pacientes:
    df = pd.DataFrame(datos_pacientes)
    
    # Filtramos para asegurar que tenemos los datos correctos antes del merge
    df_admision = df[df["Tipo"] == "Admisión"][["ID", "Nombre", "Edad", "Motivo"]]
    df_vitales = df[df["Tipo"] == "Signos Vitales"][["ID", "Temp (C)", "BP Sistolica", "BP Diastolica", "SpO2 (%)", "Estado", "Detalle Alerta"]]
    
    # Merge 
    df_final = pd.merge(df_admision, df_vitales, on="ID", how="left")
    
    # Ordenar columnas
    cols = ["ID", "Nombre", "Edad", "Motivo", "Estado", "Detalle Alerta", "Temp (C)", "BP Sistolica", "SpO2 (%)"]
    # Aseguramos que existan las columnas antes de ordenar 
    cols = [c for c in cols if c in df_final.columns]
    
    df_final = df_final[cols]

    if not os.path.exists("output_data"):
        os.makedirs("output_data")
        
    df_final.to_excel(output_file, index=False)
    print(f"\n ¡ÉXITO! Se procesaron {len(df_final)} pacientes únicos.")
    print(f" Reporte guardado en: {output_file}")
    
    # Conteo rápido para el usuario
    alertas = df_final[df_final["Estado"] == "ALERTA"].shape[0]
    print(f" RESUMEN: Se detectaron {alertas} pacientes en ESTADO CRÍTICO.")

else:
    print(" No se encontraron datos válidos.")