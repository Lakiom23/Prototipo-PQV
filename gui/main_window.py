from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, 
                               QFormLayout, QLineEdit, QPushButton, QMessageBox)
from datetime import datetime

from database.db_manager import guardar_guia
from utils.pdf_generator import generar_pdf

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Generador de Guías - Arquitectura Modular")
        self.resize(400, 450)
        
        widget_central = QWidget()
        layout_principal = QVBoxLayout()
        layout_formulario = QFormLayout()
        
        self.in_conductor = QLineEdit()
        self.in_cedula = QLineEdit()
        self.in_placa_chuto = QLineEdit()
        self.in_placa_batea = QLineEdit()
        self.in_transporte = QLineEdit()
        self.in_peso_tara = QLineEdit()
        self.in_peso_bruto = QLineEdit()
        
        layout_formulario.addRow("Conductor:", self.in_conductor)
        layout_formulario.addRow("Cédula:", self.in_cedula)
        layout_formulario.addRow("Placa Chuto:", self.in_placa_chuto)
        layout_formulario.addRow("Placa Batea:", self.in_placa_batea)
        layout_formulario.addRow("Transporte:", self.in_transporte)
        layout_formulario.addRow("Peso Tara (Kg):", self.in_peso_tara)
        layout_formulario.addRow("Peso Bruto (Kg):", self.in_peso_bruto)
        
        self.btn_generar = QPushButton("Guardar y Generar PDF")
        self.btn_generar.setStyleSheet("background-color: #27AE60; color: white; padding: 10px; font-weight: bold;")
        self.btn_generar.clicked.connect(self.procesar_datos)
        
        layout_principal.addLayout(layout_formulario)
        layout_principal.addWidget(self.btn_generar)
        widget_central.setLayout(layout_principal)
        self.setCentralWidget(widget_central)

    def procesar_datos(self):
        try:
            fecha_actual = datetime.now().strftime("%d/%m/%Y")
            tara = float(self.in_peso_tara.text())
            bruto = float(self.in_peso_bruto.text())
            neto = bruto - tara
            
            datos_dict = {
                "fecha": fecha_actual,
                "conductor": self.in_conductor.text().upper(),
                "cedula": self.in_cedula.text(),
                "placa_chuto": self.in_placa_chuto.text().upper(),
                "placa_batea": self.in_placa_batea.text().upper(),
                "transporte": self.in_transporte.text().upper(),
                "peso_tara": tara,
                "peso_bruto": bruto,
                "peso_neto": neto
            }
            
            tupla_bd = (
                datos_dict["fecha"], datos_dict["conductor"], datos_dict["cedula"], 
                datos_dict["placa_chuto"], datos_dict["placa_batea"], datos_dict["transporte"], 
                datos_dict["peso_tara"], datos_dict["peso_bruto"], datos_dict["peso_neto"]
            )
            
            
            guardar_guia(tupla_bd)
            archivo_pdf = generar_pdf(datos_dict)
            
            QMessageBox.information(self, "Éxito", f"Datos guardados.\nPDF: {archivo_pdf}")
            self.limpiar_formulario()
            
        except ValueError:
            QMessageBox.critical(self, "Error", "Verifica que los pesos sean números válidos.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def limpiar_formulario(self):
        self.in_conductor.clear()
        self.in_cedula.clear()
        self.in_placa_chuto.clear()
        self.in_placa_batea.clear()
        self.in_transporte.clear()
        self.in_peso_tara.clear()
        self.in_peso_bruto.clear()