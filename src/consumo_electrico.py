
from collections import defaultdict
import csv
from typing import List, NamedTuple, Optional, Tuple
from datetime import date, datetime
IntervaloFechas = NamedTuple("IntervaloFechas",[("inicio", date), ("fin", date)])
Factura = NamedTuple("Factura",
            [("id_vivienda", str),
            ("tipo_vivienda", str),
            ("barrio", str),
            ("tipo_tarifa", str),
            ("periodo_facturado", IntervaloFechas),
            ("coste_potencia", float),
            ("consumo_punta", float),
            ("consumo_valle", float),
            ("precio_punta", float),
            ("precio_valle", float),
            ("importe_total", float)])

#Ejercicio 1
def lee_facturas(ruta_fichero: str) -> List[Factura]:
    with open(ruta_fichero, encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        res = []
        for id_vivienda, tipo_vivienda, barrio, tipo_tarifa, periodo_inicio, periodo_fin,coste_potencia,Consumo_Punta_kWh,Consumo_Valle_kWh,Precio_KWh, Importe_Total_EUR in lector:
            periodo_inicio = datetime.strptime(periodo_inicio,"%Y-%m-%d").date()
            periodo_fin = datetime.strptime(periodo_fin, "%Y-%m-%d").date()
            periodo_facturado = IntervaloFechas(periodo_inicio,periodo_fin)
            coste_potencia = float(coste_potencia)
            Consumo_Punta_kWh = float(Consumo_Punta_kWh)
            Consumo_Valle_kWh = float(Consumo_Valle_kWh)
            if tipo_tarifa == "única":
                precio_punta = precio_valle = float(Precio_KWh)
            else:
                precio_punta,precio_valle = [float(x) for x in Precio_KWh.split("/")]  
            Importe_Total_EUR = float(Importe_Total_EUR)
            tupla = Factura(id_vivienda, tipo_vivienda, barrio, tipo_tarifa, periodo_facturado,coste_potencia,Consumo_Punta_kWh,Consumo_Valle_kWh,precio_punta,precio_valle, Importe_Total_EUR)
            res.append(tupla)
    return res

#Ejercicio 2
def extrae_precio_por_mes(facturas: List[Factura], tipo_tarifa: str) ->dict[str, tuple[float, float]]:
    dicc = {}
    for e in facturas:
        if e.tipo_tarifa == tipo_tarifa:
            fecha = e.periodo_facturado.inicio.strftime("%Y-%m")
            dicc[fecha] = ((e.precio_punta ,e.precio_valle ))
    return dicc
#Ejercicio 3
def busca_vivienda_mayor_consumo_acumulado(facturas: List[Factura]) ->tuple[str, float]:
    dicc = defaultdict(list)
    for e in facturas:
        dicc[e.id_vivienda].append( e.consumo_punta+e.consumo_valle)
    res = []
    for id,precio in dicc.items():
        res.append((id,sum(precio)))
    maximo = max(res, key=lambda t:t[1])
    return maximo
#Ejercicio 4
def barrios_mayor_consumo_valle_medio(facturas: List[Factura], top_n: int) -> List[str]:
    dicc = defaultdict(list)
    for e in facturas:
        dicc[e.barrio].append(e.consumo_valle)
    res = []
    for barrio, consumo in dicc.items():
        res.append((barrio,sum(consumo)/len(consumo)))
    maximo = sorted(res, key=lambda t:t[1],reverse=True)
    ordendos = [t[0] for t in maximo[:top_n]]
    return ordendos
        
#Ejercicio 5
def compara_importe_tipos_factura(facturas: List[Factura], id_vivienda: str)-> Optional[Tuple[str, float, float]]:
    
            
