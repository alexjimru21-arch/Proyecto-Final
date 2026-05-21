import pandas as pd
import os

RUTA_EXCEL = "datos/archivo_excel.xlsx"

def guardar_datos_excel(ventas, inventario, compras):
    if not os.path.exists('datos'):
        os.makedirs('datos')
        
    ruta = "datos/archivo_excel.xlsx"
    
    with pd.ExcelWriter(ruta, engine='openpyxl') as writer:
        pd.DataFrame(ventas).to_excel(writer, sheet_name='Ventas', index=False)
        pd.DataFrame(inventario).to_excel(writer, sheet_name='Inventario', index=False)
        pd.DataFrame(compras).to_excel(writer, sheet_name='Compras', index=False)
        
    return ruta

def leer_datos_excel(pestana):
    if os.path.exists(RUTA_EXCEL):
        try:
            df = pd.read_excel(RUTA_EXCEL, sheet_name=pestana)
            return df.to_dict(orient='records')
        except Exception as e:
            print(f"Error al leer la pestaña {pestana}: {e}")
            return []
    return []