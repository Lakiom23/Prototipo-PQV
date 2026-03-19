import sqlite3
#prueba de commit
DB_PATH = "despachos_urea.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS guias_urea (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT,
            conductor TEXT,
            cedula TEXT,
            placa_chuto TEXT,
            placa_batea TEXT,
            transporte TEXT,
            peso_tara REAL,
            peso_bruto REAL,
            peso_neto REAL
        )
    """)
    conn.commit()
    conn.close()

def guardar_guia(datos):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO guias_urea 
        (fecha, conductor, cedula, placa_chuto, placa_batea, transporte, peso_tara, peso_bruto, peso_neto)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, datos)
    conn.commit()
    conn.close()