from modelos.compra import Compra

class ControladorCompras:
    def __init__(self):
        self.historial_compras = []

    def registrar_compra_insumos(self, id_compra, proveedor, lista_insumos):
        nueva_compra = Compra(id_compra, proveedor)
        for nombre, costo in lista_insumos:
            nueva_compra.registrar_insumo(nombre, costo)
        
        self.historial_compras.append(nueva_compra)
        return f"Compra #{id_compra} registrada a {proveedor}."

    def obtener_lista_compras(self):
        lista = []
        for c in self.historial_compras:
            if isinstance(c, dict):
                lista.append(c)
                continue
                
            try:
                insumos_lista = getattr(c, '_Compra__insumos', getattr(c, 'insumos', getattr(c, 'lista_insumos', [])))
                if isinstance(insumos_lista, dict):
                    insumos_str = ", ".join([str(k) for k in insumos_lista.keys()])
                elif isinstance(insumos_lista, list) and len(insumos_lista) > 0 and isinstance(insumos_lista[0], dict):
                    insumos_str = ", ".join([str(i.get('nombre', i.get('item', ''))) for i in insumos_lista])
                elif isinstance(insumos_lista, list) and len(insumos_lista) > 0 and isinstance(insumos_lista[0], tuple):
                    insumos_str = ", ".join([str(i[0]) for i in insumos_lista])
                else:
                    insumos_str = "Insumos registrados"
            except Exception:
                insumos_str = "Insumos registrados"
            
            lista.append({
                "ID Compra": c.id_compra,
                "Proveedor": c.proveedor,
                "Insumos": insumos_str,
                "Fecha": c.fecha.strftime("%d/%m/%Y") if hasattr(c, 'fecha') and c.fecha else "",
                "Total Pagado": c.total
            })
        return lista