from fastapi import APIRouter, Query, HTTPException
from services import buscar_estacion

router = APIRouter()

@router.get("/stations/search")
def search_station(
    lat: float = Query(..., description="Latitud"),
    lng: float = Query(..., description="Longitud"),
    product: str = Query(..., description="Producto: 93, 95, 97, diesel, kerosene"),
    nearest: bool = Query(True, description="Buscar la más cercana"),
    store: bool = Query(False, description="Solo estaciones con tienda"),
    cheapest: bool = Query(False, description="Priorizar menor precio")
):
    try:
        resultado = buscar_estacion(lat, lng, product, store, cheapest)
        return {
            "success": True,
            "data": resultado
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))