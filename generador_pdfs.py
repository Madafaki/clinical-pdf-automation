import random
import os
from fpdf import FPDF

# Aseguramos que exista la carpeta
output_folder = "input_pdfs"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# --- BASES DE DATOS  ---
nombres = ["Juan", "Maria", "Carlos", "Ana", "Luis", "Elena", "Pedro", "Sofia", "Miguel", "Lucia", "Roberto", "Patricia"]
apellidos = ["Perez", "Gomez", "Lopez", "Diaz", "Hernandez", "Ruiz", "Torres", "Ramirez", "Flores", "Acosta", "Rivera"]
motivos = ["Dolor de cabeza severo", "Fiebre persistente", "Chequeo anual rutinario", "Dolor abdominal agudo", "Traumatismo leve", "Dificultad respiratoria", "Reacción alérgica"]
aseguradoras = ["MetLife", "GNP Seguros", "AXA Salud", "Seguro Popular", "Sin Aseguradora"]

# Texto de relleno 
aviso_legal = "ESTE DOCUMENTO CONTIENE INFORMACIÓN CONFIDENCIAL PROPIEDAD DE HOSPITAL GENERAL S.A. DE C.V. SU DIVULGACIÓN NO AUTORIZADA ESTÁ PENADA POR LA LEY DE PROTECCIÓN DE DATOS."
direccion_hospital = "Av. de la Salud 123, Zona Centro, CP 76000. Tel: (442) 555-0000"

class PDFMedico(FPDF):
    def footer(self):
        # Pie de página con "ruido" legal en todas las hojas
        self.set_y(-25)
        self.set_font('Arial', 'I', 8)
        self.multi_cell(0, 4, aviso_legal, align='C')
        self.ln(2)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def crear_formulario_admision(id_paciente, nombre_completo):
    pdf = PDFMedico()
    pdf.add_page()
    
    # Encabezado 
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, txt="CENTRO MÉDICO REGIONAL", ln=1, align='C')
    pdf.set_font("Arial", size=9)
    pdf.cell(0, 5, txt=direccion_hospital, ln=1, align='C')
    pdf.ln(10)
    
    # Título del Documento
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, txt="HOJA DE ADMISIÓN Y REGISTRO", ln=1, align='L')
    pdf.ln(5)
    
    # Datos Generales
    edad = random.randint(18, 90)
    motivo = random.choice(motivos)
    seguro = random.choice(aseguradoras)
    poliza = random.randint(1000000, 9999999) # Número largo que podría confundirse con ID
    
    pdf.set_font("Arial", size=11)
    # Agregamos "ruido" de formato con líneas
    pdf.cell(0, 8, txt=f"Fecha de Ingreso: 29/01/2026          Hora: {random.randint(8,23)}:{random.randint(10,59)}", ln=1)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y()) 
    pdf.ln(5)
    
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(40, 8, txt="ID Paciente:", border=0)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, txt=id_paciente, ln=1)
    
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(40, 8, txt="Nombre:", border=0)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, txt=nombre_completo, ln=1)
    
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(40, 8, txt="Edad:", border=0)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, txt=f"{edad} años", ln=1)
    
    pdf.ln(5)
    
    # Sección de Seguro (ruido para el script)
    pdf.set_fill_color(240, 240, 240)
    pdf.cell(0, 8, txt=" INFORMACIÓN ADMINISTRATIVA / SEGURO", ln=1, fill=True)
    pdf.cell(0, 8, txt=f"Aseguradora: {seguro}", ln=1)
    pdf.cell(0, 8, txt=f"No. Póliza: {poliza}", ln=1) 
    pdf.ln(5)

    pdf.set_fill_color(240, 240, 240)
    pdf.cell(0, 8, txt=" MOTIVO DE CONSULTA", ln=1, fill=True)
    pdf.multi_cell(0, 8, txt=motivo)
    
    filename = f"{output_folder}/Admision_{id_paciente}.pdf"
    pdf.output(filename)

def crear_signos_vitales(id_paciente, nombre_completo):
    pdf = PDFMedico()
    pdf.add_page()
    
    # Encabezado
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, txt="LABORATORIO CLÍNICO - URGENCIAS", ln=1, align='C')
    pdf.set_font("Arial", size=9)
    pdf.cell(0, 5, txt=direccion_hospital, ln=1, align='C')
    pdf.ln(10)
    
    # Generación de valores médicos
    temp = round(random.uniform(36.0, 37.0), 1) if random.random() > 0.2 else round(random.uniform(37.6, 40.0), 1)
    sistolica = random.randint(110, 130) if random.random() > 0.2 else random.randint(140, 180)
    diastolica = random.randint(70, 85)
    hr = random.randint(60, 100)
    spo2 = random.randint(90, 99)
    folio_lab = random.randint(5000, 9000) 

    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, txt=f"Folio Laboratorio: #{folio_lab}", ln=1, align='R')
    
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, txt="REPORTE DE SIGNOS VITALES", ln=1, align='L')
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(10)

    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, txt=f"Paciente: {nombre_completo} (ID: {id_paciente})", ln=1)
    pdf.ln(5)
    
    # Tabla simulada
    pdf.cell(100, 10, txt="Parámetro", border=1, align='C')
    pdf.cell(50, 10, txt="Valor", border=1, align='C')
    pdf.ln()
    
    pdf.cell(100, 10, txt="Temperatura Corporal", border=1)
    pdf.cell(50, 10, txt=f"{temp} C", border=1, align='C')
    pdf.ln()
    
    pdf.cell(100, 10, txt="Presión Arterial (BP)", border=1)
    pdf.cell(50, 10, txt=f"{sistolica}/{diastolica} mmHg", border=1, align='C')
    pdf.ln()
    
    pdf.cell(100, 10, txt="Frecuencia Cardiaca", border=1)
    pdf.cell(50, 10, txt=f"{hr} bpm", border=1, align='C')
    pdf.ln()
    
    pdf.cell(100, 10, txt="Saturación de Oxígeno (SpO2)", border=1)
    pdf.cell(50, 10, txt=f"{spo2}%", border=1, align='C')
    pdf.ln()
    
    # Nota del enfermero
    pdf.ln(5)
    pdf.set_font("Arial", 'I', 10)
    pdf.multi_cell(0, 5, txt="Notas: Paciente refiere malestar generalizado. Se recomienda monitoreo continuo si los valores exceden los rangos normales establecidos por la NOM-004-SSA3-2012.")

    filename = f"{output_folder}/Vitals_{id_paciente}.pdf"
    pdf.output(filename)

# --- Generación ---
print("--- Generando 50 Expedientes Clínicos Complejos ---")

# Limpiar carpeta vieja para no mezclar
for f in os.listdir(output_folder):
    os.remove(os.path.join(output_folder, f))

for i in range(1, 51): 
    p_id = f"P{1000+i}"
    p_nombre = f"{random.choice(nombres)} {random.choice(apellidos)}"
    
    crear_formulario_admision(p_id, p_nombre)
    crear_signos_vitales(p_id, p_nombre)

print(f"¡Listo! Se generaron 100 archivos PDF en '{output_folder}'.")