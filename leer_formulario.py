import gspread
from google.oauth2.service_account import Credentials

# Permisos necesarios
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

# Archivo de credenciales descargado desde Google Cloud
ARCHIVO_CREDENCIALES = "credenciales.json"

# Nombre exacto de la hoja de cálculo
NOMBRE_HOJA = "Respuestas formulario "

# Autenticación
credenciales = Credentials.from_service_account_file(
    ARCHIVO_CREDENCIALES,
    scopes=SCOPES
)

cliente = gspread.authorize(credenciales)

# Mostrar las hojas a las que tiene acceso la cuenta
print("Hojas disponibles:")
for archivo in cliente.openall():
    print("-", archivo.title)

# Abrir la hoja correcta
hoja = cliente.open(NOMBRE_HOJA).sheet1

# Obtener todas las respuestas del formulario
respuestas = hoja.get_all_records()

print("\nRespuestas recibidas:")

# Mostrar cada respuesta
for i, respuesta in enumerate(respuestas, start=1):
    print(f"\nRespuesta #{i}")

    for pregunta, valor in respuesta.items():
        print(f"{pregunta}: {valor}")