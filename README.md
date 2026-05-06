# Fuel Station API 🚗⛽

API REST desarrollada en Python con FastAPI para buscar estaciones de combustible en Chile, utilizando los datos de [Bencina en Línea](https://www.bencinaenlinea.cl/) de la Comisión Nacional de Energía (CNE).

## Requisitos

- Python 3.10+
- pip

## Instalación

1. Clona el repositorio:

```bash
   git clone https://github.com/romeroro4444/fuel-api.git
   cd fuel-api
```

2. Instala las dependencias:

```bash
   pip install -r requirements.txt
```

3. Crea un archivo `.env` en la raíz del proyecto con tu token de la CNE:
   CNE_TOKEN="tu_token_aqui"

> El token se obtiene haciendo un POST a `https://api.cne.cl/api/login` con tu email y contraseña registrados en [api.cne.cl]:
>
> ```json
> {
>   "email": "tu_correo@gmail.com",
>   "password": "tu_contraseña"
> }
> ```

4. Levanta el servidor:

```bash
   uvicorn main:app --reload
```

5. Abre el navegador en `http://localhost:8000/docs` para ver la documentación interactiva.

## Estructura del Proyecto

fuel-api/
├── main.py # Punto de entrada, configuración de la app
├── routes.py # Endpoints de la API
├── services.py # Lógica de negocio y casos de búsqueda
├── client.py # Conexión con la API de la CNE
├── models.py # Modelos de datos
├── .env # Variables de entorno (no se sube a GitHub)
├── requirements.txt # Dependencias del proyecto
└── README.md

## Uso

### Endpoint

GET /api/stations/search

### Parámetros

| Parámetro | Tipo   | Requerido | Descripción                                                 |
| --------- | ------ | --------- | ----------------------------------------------------------- |
| lat       | float  | ✅        | Latitud                                                     |
| lng       | float  | ✅        | Longitud                                                    |
| product   | string | ✅        | Tipo de combustible: `93`, `95`, `97`, `diesel`, `kerosene` |
| nearest   | bool   | ❌        | Buscar la más cercana (default: `true`)                     |
| store     | bool   | ❌        | Solo estaciones con tienda (default: `false`)               |
| cheapest  | bool   | ❌        | Priorizar menor precio (default: `false`)                   |

### Casos de Búsqueda

| nearest | store | cheapest | Resultado                                      |
| ------- | ----- | -------- | ---------------------------------------------- |
| true    | false | false    | Estación más cercana                           |
| true    | false | true     | Estación más cercana con menor precio          |
| true    | true  | false    | Estación más cercana con tienda                |
| true    | true  | true     | Estación más cercana con tienda y menor precio |

### Ejemplo de Request

```bash
curl -X 'GET' \
  'http://localhost:8000/api/stations/search?lat=-33.4489&lng=-70.6693&product=93&store=false&cheapest=false' \
  -H 'accept: application/json'
```

### Ejemplo de Response

```json
{
  "success": true,
  "data": {
    "id": "sh01007",
    "compania": "SHELL",
    "direccion": "BRASIL 154",
    "comuna": "Santiago Centro",
    "region": "Metropolitana de Santiago",
    "latitud": -33.44241788189269,
    "longitud": -70.66533923149109,
    "distancia(lineal)": 0.0076,
    "precio_93": 1535.0,
    "precios": [
      { "producto": "93", "precio": "1535.000", "fecha": "2026-04-16" },
      { "producto": "95", "precio": "1582.000", "fecha": "2026-04-16" },
      { "producto": "97", "precio": "1632.000", "fecha": "2026-04-16" },
      { "producto": "DI", "precio": "1559.000", "fecha": "2026-04-16" }
    ],
    "tiene_tienda": true
  }
}
```

### Errores

| Código | Descripción                                                             |
| ------ | ----------------------------------------------------------------------- |
| 400    | Parámetros inválidos (producto no válido, no se encontraron estaciones) |
| 500    | Error interno del servidor                                              |

## Tecnologías

- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [Requests](https://requests.readthedocs.io/)
- [Python-dotenv](https://pypi.org/project/python-dotenv/)
