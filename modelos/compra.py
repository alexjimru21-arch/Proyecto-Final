from datetime import datetime

class Compra:
    def __init__(self, id_compra, proveedor):
        self.id_compra = id_compra
        self.proveedor = proveedor
        self.__insumos = []
        self.total = 0.0
        self.fecha = datetime.now()

    def registrar_insumo(self, nombre_insumo, costo):
        self.__insumos.append({"nombre": nombre_insumo, "costo": costo})
        self.total += costo