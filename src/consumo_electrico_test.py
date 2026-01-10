from consumo_electrico import *

ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/Consumos_Electricos/data/CSV de la sesión 1"
lectura = lee_facturas(ruta)
print(f"Se han registrados {len(lectura)} facturas")
for e in lectura[-2:]:
    print(e)
    
ejercicio2 = extrae_precio_por_mes(lectura,tipo_tarifa="tramos")
for e in ejercicio2.items():
    print(e)
    
ejercicio3 = busca_vivienda_mayor_consumo_acumulado(lectura)
print(ejercicio3)

ejercicio4 = barrios_mayor_consumo_valle_medio(lectura, 3)
print(ejercicio4)