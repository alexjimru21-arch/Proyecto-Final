from datetime import datetime

class Venta:
    def __init__(self, id_venta):
        self.id_venta = id_venta
        self.fecha = datetime.now()
        self.items = []
        self.total = 0.0

    def agregar_item(self, producto, cantidad):
        subtotal = producto.precio * cantidad
        self.items.append((producto, cantidad, subtotal))
        self.total += subtotal

    def generar_ticket(self):
        print(f"Ticket # {self.id_venta} | Fecha: {self.fecha.strftime('%d/%m/%Y %H:%M')}")
        for p, cant, sub in self.items:
            print(f"{p.nombre} x{cant} ... ${sub}")
        print(f"TOTAL: ${self.total}")