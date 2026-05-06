import requests
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL = os.getenv("CNE_EMAIL")
PASSWORD = os.getenv("CNE_PASSWORD")
BASE_URL = "https://api.cne.cl/api/v4/estaciones"
LOGIN_URL = "https://api.cne.cl/api/login"

def obtener_token():
    if not EMAIL or not PASSWORD:
        raise Exception("Credenciales no configuradas. Revisa el archivo .env")
    
    response = requests.post(LOGIN_URL, data={
        "email": EMAIL,
        "password": PASSWORD
    })
    
    if response.status_code != 200:
        raise Exception(f"Error al obtener token: {response.status_code}")
    
    return response.json().get("token")

def obtener_estaciones():
    token = obtener_token()
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = requests.get(BASE_URL, headers=headers)
    
    if response.status_code != 200:
        raise Exception(f"Error al obtener estaciones: {response.status_code}")
    
    return response.json()