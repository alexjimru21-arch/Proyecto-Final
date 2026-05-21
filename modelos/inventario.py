class Inventario:
    def __init__(self):
        self.productos = {} 

    def agregar_producto(self, producto, cantidad):
        """Agrega un producto nuevo o suma stock si ya existe"""
        if producto.id_producto in self.productos:
            self.productos[producto.id_producto]['cantidad'] += cantidad
        else:
            self.productos[producto.id_producto] = {
                'objeto': producto, 
                'cantidad': cantidad
            }

    def reducir_stock(self, id_producto, cantidad):
        """Resta la cantidad del inventario si hay suficiente stock"""
        if id_producto in self.productos:
            stock_actual = self.productos[id_producto]['cantidad']
            if stock_actual >= cantidad:
                self.productos[id_producto]['cantidad'] -= cantidad
                return True
        return False

    def obtener_producto(self, id_producto):
        """Busca un producto por su ID"""
        if id_producto in self.productos:
            return self.productos[id_producto]['objeto']
        return None

    def eliminar_producto(self, id_producto):
        """Elimina un producto del inventario por su ID"""
        if id_producto in self.productos:
            del self.productos[id_producto]
            return True
        return False

    def modificar_producto(self, id_producto, nombre=None, precio=None, cantidad=None):
        """Modifica atributos del producto y/o su cantidad en inventario"""
        if id_producto in self.productos:
            prod = self.productos[id_producto]['objeto']
            if nombre is not None:
                prod.nombre = nombre
            if precio is not None:
                prod.precio = precio
            if cantidad is not None:
                self.productos[id_producto]['cantidad'] = cantidad
            return True
        return False