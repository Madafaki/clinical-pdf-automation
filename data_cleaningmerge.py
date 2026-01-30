import pdfplumber
import re
import os
import pandas as pd

# Carpetas
input_folder = "input_pdfs"
output_file = "output_data/Data_Clinic.xlsx"

# Listas para guardar la data que vayamos encontrando
datos_pacientes = []

print("--- Iniciando Análisis de Documentos Médicos ---")

# 1. BARRIDO DE ARCHIVOS
for filename in os.listdir(input_folder):
    if filename.endswith(".pdf"):
        filepath = os.path.join(input_folder, filename)
        
        # Abrimos el PDF con pdfplumber
        with pdfplumber.open(filepath) as pdf:
            first_page = pdf.pages[0]
            text = first_page.extract_text()
            
            # --- LÓGICA DE CLASIFICACIÓN ---
            
            # CASO A: Es un Formulario de Admisión
            if "ADMISIÓN" in text:
                print(f" Procesando Admisión: {filename}")
                
                # Usamos REGEX (Expresiones Regulares) para buscar patrones
                # r"Texto: (lo que quiero capturar)"
                id_match = re.search(r"ID Paciente: (\w+)", text)
                nombre_match = re.search(r"Nombre: (.+)", text)
                edad_match = re.search(r"Edad: (\d+)", text)
                motivo_match = re.search(r"Motivo de Visita: (.+)", text)
                
                if id_match:
                    # Guardamos en un diccionario temporal
                    datos_pacientes.append({
                        "Tipo": "Admisión",
                        "ID": id_match.group(1),
                        "Nombre": nombre_match.group(1),
                        "Edad": int(edad_match.group(1)),
                        "Motivo": motivo_match.group(1),
                        "Estado": "Pendiente de Signos" # Aún no sabemos sus vitales
                    })

            # CASO B: Es un Reporte de Signos Vitales
            elif "SIGNOS VITALES" in text:
                print(f" Procesando Vitales: {filename}")
                
                # Regex para extraer números médicos
                id_match = re.search(r"\(ID: (\w+)\)", text) # Busca el ID entre paréntesis
                temp_match = re.search(r"Temperatura: (\d+\.\d+)", text)
                bp_match = re.search(r"Presión Arterial \(BP\): (\d+)/(\d+)", text)
                hr_match = re.search(r"Frecuencia Cardiaca: (\d+)", text)
                spo2_match = re.search(r"SpO2: (\d+)", text)
                
                if id_match and bp_match:
                    pid = id_match.group(1)
                    temp = float(temp_match.group(1))
                    sistolica = int(bp_match.group(1))
                    diastolica = int(bp_match.group(2))
                    spo2 = int(spo2_match.group(1))
                    
                    # Evaluación simple de estado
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
# 2.  LIMPIEZA DE DATOS (NUEVO)
if datos_pacientes:
    df = pd.DataFrame(datos_pacientes)
    
    # Separamos en dos tablas: Admisiones y Vitales
    df_admision = df[df["Tipo"] == "Admisión"][["ID", "Nombre", "Edad", "Motivo"]]
    df_vitales = df[df["Tipo"] == "Signos Vitales"][["ID", "Temp (C)", "BP Sistolica", "BP Diastolica", "SpO2 (%)", "Estado", "Detalle Alerta"]]
    
    # Unimos las tablas usando el "ID" como llave
    df_final = pd.merge(df_admision, df_vitales, on="ID", how="left")
    
    # Reordenamos columnas 
    columnas_ordenadas = [
        "ID", "Nombre", "Edad", "Motivo", 
        "Estado", "Detalle Alerta", # Ponemos el triage primero para que el doctor lo vea rápido
        "Temp (C)", "BP Sistolica", "BP Diastolica", "SpO2 (%)"
    ]
    df_final = df_final[columnas_ordenadas]

    # Guardamos a Excel
    if not os.path.exists("output_data"):
        os.makedirs("output_data")
        
    df_final.to_excel(output_file, index=False)
    print(f"\n ¡ÉXITO TOTAL! Reporte consolidado en: {output_file}")

else:
    print(" No se encontraron datos.")