from modelos.producto import Pan, Bebida

class ControladorProductos:
    def __init__(self, inventario):
        self.inventario = inventario

    def registrar_nuevo_producto(self, id_p, nombre, precio, stock_inicial, tipo="Pan"):
        if id_p in self.inventario.productos:
            return f"Error: El ID {id_p} ya existe."
        
        if tipo.lower() == "bebida":
            nuevo = Bebida(id_p, nombre, precio)
        else:
            nuevo = Pan(id_p, nombre, precio)
            
        self.inventario.agregar_producto(nuevo, stock_inicial)
        return f"{nuevo.obtener_tipo()} '{nombre}' registrado con éxito."

    def obtener_lista_productos(self):
        lista = []
        for id_p, datos in self.inventario.productos.items():
            p = datos['objeto']
            lista.append({
                "id": id_p,
                "nombre": p.nombre,
                "precio": p.precio,
                "stock": datos['cantidad'],
                "tipo": p.obtener_tipo(),
                "valor_total": p.precio * datos['cantidad']
            })
        return lista

    def eliminar_producto(self, id_p):
        if id_p in self.inventario.productos:
            self.inventario.eliminar_producto(id_p)
            return True, f"Producto {id_p} eliminado."
        return False, f"Error: ID {id_p} no existe."

    def modificar_producto(self, id_p, nombre=None, precio=None, stock=None):
        if id_p not in self.inventario.productos:
            return False, f"Error: ID {id_p} no existe."
        self.inventario.modificar_producto(id_p, nombre=nombre, precio=precio, cantidad=stock)
        return True, f"Producto {id_p} modificado con éxito."