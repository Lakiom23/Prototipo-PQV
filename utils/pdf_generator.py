from fpdf import FPDF
from datetime import datetime

def generar_pdf(datos_dict):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    
    pdf.cell(0, 10, "GUÍA DE DESPACHO - UREA GRANULAR", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    
    pdf.set_font("Helvetica", size=12)
    
    lineas = [
        f"FECHA: {datos_dict['fecha']}",
        f"CONDUCTOR: {datos_dict['conductor']}",
        f"CÉDULA: {datos_dict['cedula']}",
        f"PLACA CHUTO: {datos_dict['placa_chuto']}",
        f"PLACA BATEA: {datos_dict['placa_batea']}",
        f"TRANSPORTE: {datos_dict['transporte']}",
        "",
        f"PESO TARA: {datos_dict['peso_tara']} Kg",
        f"PESO BRUTO: {datos_dict['peso_bruto']} Kg",
        f"PESO NETO: {datos_dict['peso_neto']} Kg"
    ]
    
    for linea in lineas:
        pdf.cell(0, 8, txt=linea, new_x="LMARGIN", new_y="NEXT")
        
    nombre_archivo = f"GUIA_UREA_{datos_dict['cedula']}_{datetime.now().strftime('%H%M%S')}.pdf"
    pdf.output(nombre_archivo)
    return nombre_archivo