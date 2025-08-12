from pyairtable import Table

# --- Configuración de Airtable ---
# IMPORTANTE: Reemplaza estos valores con los tuyos si son diferentes.
AIRTABLE_API_KEY = "patmuGaWsLUt9UBMm.7765fcfc5fb77bcb216481fb4c409823eac7db5ef4bd17b286b83d38b5a6c421"
AIRTABLE_BASE_ID = "appYJ16g84LgQD1Gw"
TABLE_NAME_USUARIOS = "usuario"

# --- Definición de las Tablas ---
# Se exporta directamente el objeto 'Table' para interactuar con la base de datos.

# Tabla de Usuarios
TablaUsuario = Table(AIRTABLE_API_KEY, AIRTABLE_BASE_ID, TABLE_NAME_USUARIOS)

# Tabla de Bioenergía
TABLE_NAME_BIOENERGIA = "bioenergia"
TablaBioenergia = Table(AIRTABLE_API_KEY, AIRTABLE_BASE_ID, TABLE_NAME_BIOENERGIA)
