import re
import requests
from io import BytesIO
from datetime import datetime
from pdfminer.high_level import extract_text
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from functools import cache

app = FastAPI()

INICIO = "01/01"
FIN = "31/12"


@cache
def extraer_especiales(year):
    url = f"https://www.ree.es/sites/default/files/12_CLIENTES/Documentos/Documentacion-Simel/Calendario_SIMEL_{year}.pdf"
    r = requests.get(url)
    r.raise_for_status()

    texto = extract_text(BytesIO(r.content))
    fechas_extraidas = re.findall(r"\b\d{2}/\d{2}/\d{4}\b", texto)
    especiales = []
    start : bool = False

    for f in fechas_extraidas:
        ddmm = f[:5]  # toma solo "DD/MM"
        if not start:
            if ddmm == INICIO:
                start = True
                especiales.append(f)
        else:
            if ddmm == FIN:  # última fecha
                especiales.append(f)
                break
            if f not in especiales:
                especiales.append(f)
    '''
    # Convertimos a datetime
    fechas_dt = [datetime.strptime(f, "%d/%m/%Y") for f in especiales]

    # Ordenamos
    fechas_dt.sort()

    # Convertimos de nuevo a strings
    especiales = [f.strftime("%d/%m/%Y") for f in fechas_dt]
    '''

    return especiales

# Endpoint FastAPI
@app.get("/especiales/{year}")
def especiales(year: int):
    try:
        fechas = extraer_especiales(year)
        return {"year": year, "fechas": fechas}
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print("Error 404: URL no encontrada") 
            raise HTTPException(status_code=404,detail=f"Año {year} no disponible")
        else:
            raise HTTPException(status_code=e.response.status_code)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
