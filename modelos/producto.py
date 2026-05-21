from abc import ABC, abstractmethod

class Producto(ABC):
    def __init__(self, id_producto, nombre, precio, stock_minimo=5):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio
        self.stock_minimo = stock_minimo

    @abstractmethod
    def obtener_tipo(self):
        pass
    
    def get_precio(self):
        return self.__precio

    def set_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
    
    def __str__(self):
        return f"[{self.obtener_tipo()}] {self.nombre} - ${self.precio}"

class Pan(Producto):
    def __init__(self, id_producto, nombre, precio, stock_minimo=5):
        super().__init__(id_producto, nombre, precio, stock_minimo)

    def obtener_tipo(self):
        return "Pan"

class Bebida(Producto):
    def __init__(self, id_producto, nombre, precio, stock_minimo=5):
        super().__init__(id_producto, nombre, precio, stock_minimo)

    def obtener_tipo(self):
        return "Bebida"