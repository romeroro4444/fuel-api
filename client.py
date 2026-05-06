import requests
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("CNE_TOKEN")
BASE_URL = "https://api.cne.cl/api/v4/estaciones"

def obtener_estaciones():
    if not TOKEN:
        raise Exception("Token no configurado. Revisa el archivo .env")
    
    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }
    
    response = requests.get(BASE_URL, headers=headers)
    
    if response.status_code != 200:
        raise Exception(f"Error al obtener estaciones: {response.status_code}")
    
    return response.json()