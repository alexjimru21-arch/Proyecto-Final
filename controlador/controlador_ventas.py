from modelos.venta import Venta

class ControladorVentas:
    def __init__(self, inventario):
        self.inventario = inventario
        self.historial_ventas = []

    def crear_venta(self, id_ticket):
        return Venta(id_ticket)

    def agregar_producto_a_venta(self, venta, id_producto, cantidad):
        if cantidad <= 0:
            return False, "La cantidad debe ser mayor a cero."
        
        if id_producto not in self.inventario.productos:
            return False, "Producto no encontrado."

        stock_actual = self.inventario.productos[id_producto]['cantidad']
        if stock_actual >= cantidad:
            producto = self.inventario.productos[id_producto]['objeto']
            venta.agregar_item(producto, cantidad)
            return True, f"Agregado: {producto.nombre}."
        else:
            return False, f"Stock insuficiente. Solo quedan {stock_actual} piezas."

    def finalizar_venta(self, venta):
        """Reduce el stock y guarda la venta en el historial"""
        for producto, cantidad, _ in venta.items:
            self.inventario.reducir_stock(producto.id_producto, cantidad)
        self.historial_ventas.append(venta)

    def obtener_lista_todas_las_ventas(self):
        """Prepara el historial de ventas para el Excel"""
        lista = []
        for v in self.historial_ventas:
            detalles = ", ".join([f"{item[0].nombre}({item[1]})" for item in v.items])
            
            lista.append({
                "Ticket": v.id_venta,
                "Fecha": v.fecha.strftime("%d/%m/%Y %H:%M"),
                "Productos": detalles,
                "Total Cobrado": v.total
            })
        return lista