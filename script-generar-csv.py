import csv
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker('es_MX')

NUM_REGISTROS = 20000
OUTPUT_FILE = "datos_delictivos_no_normalizados.csv"

# Catálogos de delitos (puedes agregar más si quieres)
tipos_delito = [
    ("Robo", "Media"),
    ("Asalto", "Alta"),
    ("Homicidio", "Muy Alta"),
    ("Fraude", "Media"),
    ("Secuestro", "Muy Alta"),
    ("Extorsión", "Alta"),
    ("Violencia familiar", "Media"),
    ("Tráfico de drogas", "Muy Alta")
]

delitos = {
    "Robo": ["Robo de vehículo", "Robo a casa habitación", "Robo a negocio", "Robo a transeúnte"],
    "Asalto": ["Asalto a mano armada", "Asalto en transporte público", "Asalto en vía pública"],
    "Homicidio": ["Homicidio doloso", "Homicidio culposo"],
    "Fraude": ["Fraude bancario", "Fraude cibernético", "Fraude inmobiliario"],
    "Secuestro": ["Secuestro exprés", "Secuestro virtual"],
    "Extorsión": ["Extorsión telefónica", "Extorsión por cobro de piso"],
    "Violencia familiar": ["Violencia intrafamiliar"],
    "Tráfico de drogas": ["Narcomenudeo", "Tráfico de estupefacientes"]
}

estatuses = ["Detenido", "En proceso", "Liberado", "Investigación"]

def generar_curp():
    """CURP de 18 caracteres más realista"""
    letras = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=4))
    numeros = ''.join(random.choices("0123456789", k=6))
    sexo = random.choice("HM")
    estado_curp = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=2))
    resto = ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=5))
    return letras + numeros + sexo + estado_curp + resto

def random_fecha():
    start = datetime(2020, 1, 1)
    end = datetime(2025, 12, 31)
    delta = end - start
    return (start + timedelta(days=random.randint(0, delta.days))).date()

def random_hora():
    return f"{random.randint(0,23):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"

# ==================== GENERAR CSV ====================
with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow([
        "nombre","apellido","curp","edad","domicilio",
        "delito","tipo_delito","gravedad",
        "fecha","hora",
        "estado","ciudad","colonia",
        "estatus",
        "reincidente","numero_delitos","peso_delito","indice_delictivo"
    ])

    for _ in range(NUM_REGISTROS):
        # Datos reales con Faker
        nombre = fake.first_name()
        apellido = fake.last_name()
        curp = generar_curp()
        edad = random.randint(18, 75)
        domicilio = fake.street_address()

        # Delito
        tipo, gravedad = random.choice(tipos_delito)
        delito = random.choice(delitos[tipo])

        # Ubicación real de todo México
        estado = fake.state()                    # Ej: "Oaxaca", "Jalisco", "Nuevo León", etc.
        ciudad = fake.city()
        colonia = fake.neighborhood() if hasattr(fake, 'neighborhood') else fake.street_name()

        fecha = random_fecha()
        hora = random_hora()

        estatus = random.choice(estatuses)
        reincidente = random.choice([0, 1])
        numero_delitos = random.randint(1, 12)
        peso_delito = round(random.uniform(0.5, 10.0), 2)
        indice_delictivo = round(numero_delitos * peso_delito, 2)

        writer.writerow([
            nombre, apellido, curp, edad, domicilio,
            delito, tipo, gravedad,
            fecha, hora,
            estado, ciudad, colonia,
            estatus,
            reincidente, numero_delitos, peso_delito, indice_delictivo
        ])

print(f"EXITO!! CSV generado: {OUTPUT_FILE} con {NUM_REGISTROS:,} registros reales de todo México")