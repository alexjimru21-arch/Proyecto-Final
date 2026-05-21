import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from controlador.controlador_productos import ControladorProductos
from controlador.controlador_ventas import ControladorVentas
from controlador.controlador_compras import ControladorCompras
from modelos.inventario import Inventario
from controlador.exportador import guardar_datos_excel

class InterfazPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title("Panadería 'El Bolillo' (UAG)")
        self.root.geometry("600x400")
        self.inventario = Inventario()
        self.ctrl_prod = ControladorProductos(self.inventario)
        self.ctrl_ventas = ControladorVentas(self.inventario)
        self.ctrl_compras = ControladorCompras()

        self.cargar_datos_iniciales()

        self.frame_principal = tk.Frame(self.root)
        self.frame_principal.pack(pady=20)

        tk.Label(self.frame_principal, text="PANADERÍA 'EL BOLILLO' (UAG)", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.frame_principal, text="Inventario (Ver y Registrar)", command=self.mostrar_inventario, width=30).pack(pady=5)
        tk.Button(self.frame_principal, text="Ventas (Nueva Venta)", command=self.mostrar_ventas, width=30).pack(pady=5)
        tk.Button(self.frame_principal, text="Compras (Registro de Insumos)", command=self.mostrar_compras, width=30).pack(pady=5)
        tk.Button(self.frame_principal, text="Exportar Reporte a Excel", command=self.exportar_datos, width=30).pack(pady=5)
        tk.Button(self.frame_principal, text="Salir", command=self.root.quit, width=30).pack(pady=5)

    def cargar_datos_iniciales(self):
        self.ctrl_prod.registrar_nuevo_producto(1, "Concha de Vainilla", 15.0, 50, "Pan")
        self.ctrl_prod.registrar_nuevo_producto(2, "Bolillo", 2.5, 100, "Pan")
        self.ctrl_prod.registrar_nuevo_producto(3, "Leche 1L", 28.0, 20, "Bebida")

    def mostrar_inventario(self):
        ventana = tk.Toplevel(self.root)
        ventana.title("Gestión de Inventario")
        ventana.geometry("500x400")

        frame_lista = tk.Frame(ventana)
        frame_lista.pack(pady=10)

        tk.Label(frame_lista, text="Stock Actual", font=("Arial", 12, "bold")).pack()

        self.listbox_productos = tk.Listbox(frame_lista, width=60, height=10)
        self.listbox_productos.pack()

        self.actualizar_lista_productos()

        frame_btns = tk.Frame(frame_lista)
        frame_btns.pack(pady=10)

        tk.Button(frame_btns, text="Registrar Nuevo Producto", command=self.registrar_producto, width=20).grid(row=0, column=0, padx=5)
        tk.Button(frame_btns, text="Modificar Producto", command=self.modificar_producto, width=20).grid(row=0, column=1, padx=5)
        tk.Button(frame_btns, text="Eliminar Producto", command=self.eliminar_producto, width=20).grid(row=0, column=2, padx=5)

    def actualizar_lista_productos(self):
        self.listbox_productos.delete(0, tk.END)
        productos = self.ctrl_prod.obtener_lista_productos()
        self.productos_cache = productos
        for p in productos:
            self.listbox_productos.insert(tk.END, f"ID: {p['id']} | {p['nombre']} | Stock: {p['stock']} | Precio: ${p['precio']}")

    def eliminar_producto(self):
        sel = self.listbox_productos.curselection()
        if not sel:
            messagebox.showerror("Error", "Seleccione un producto para eliminar.")
            return
        idx = sel[0]
        prod = self.productos_cache[idx]
        id_p = prod['id']
        if messagebox.askyesno("Confirmar", f"¿Eliminar producto ID {id_p}? Esta acción no se puede deshacer."):
            ok, msj = self.ctrl_prod.eliminar_producto(id_p)
            if ok:
                messagebox.showinfo("Eliminado", msj)
                self.actualizar_lista_productos()
            else:
                messagebox.showerror("Error", msj)

    def modificar_producto(self):
        sel = self.listbox_productos.curselection()
        if not sel:
            messagebox.showerror("Error", "Seleccione un producto para modificar.")
            return
        idx = sel[0]
        prod = self.productos_cache[idx]
        id_p = prod['id']

        ventana_mod = tk.Toplevel(self.root)
        ventana_mod.title(f"Modificar Producto #{id_p}")
        ventana_mod.geometry("320x220")

        tk.Label(ventana_mod, text="Nombre:").grid(row=0, column=0, padx=10, pady=5)
        entry_nom = tk.Entry(ventana_mod)
        entry_nom.grid(row=0, column=1, padx=10, pady=5)
        entry_nom.insert(0, prod['nombre'])

        tk.Label(ventana_mod, text="Precio:").grid(row=1, column=0, padx=10, pady=5)
        entry_pre = tk.Entry(ventana_mod)
        entry_pre.grid(row=1, column=1, padx=10, pady=5)
        entry_pre.insert(0, str(prod['precio']))

        tk.Label(ventana_mod, text="Stock:").grid(row=2, column=0, padx=10, pady=5)
        entry_stock = tk.Entry(ventana_mod)
        entry_stock.grid(row=2, column=1, padx=10, pady=5)
        entry_stock.insert(0, str(prod['stock']))

        def guardar_campos():
            try:
                nom = entry_nom.get().strip()
                if not nom or not entry_pre.get() or not entry_stock.get():
                    messagebox.showerror("Error", "Todos los campos son obligatorios.")
                    return
                
                pre = float(entry_pre.get())
                stock = int(entry_stock.get())
                if pre <= 0 or stock < 0:
                    messagebox.showerror("Error", "Precio debe ser positivo y stock no negativo.")
                    return
                ok, msj = self.ctrl_prod.modificar_producto(id_p, nombre=nom, precio=pre, stock=stock)
                if ok:
                    messagebox.showinfo("Modificado", msj)
                    ventana_mod.destroy()
                    self.actualizar_lista_productos()
                else:
                    messagebox.showerror("Error", msj)
            except ValueError:
                messagebox.showerror("Error", "Ingrese valores válidos para precio y stock.")

        tk.Button(ventana_mod, text="Guardar Cambios", command=guardar_campos).grid(row=3, column=0, columnspan=2, pady=10)

    def registrar_producto(self):
        ventana_reg = tk.Toplevel(self.root)
        ventana_reg.title("Registrar Nuevo Producto")
        ventana_reg.geometry("320x250")

        tk.Label(ventana_reg, text="ID único:").grid(row=0, column=0, padx=10, pady=5)
        entry_id = tk.Entry(ventana_reg)
        entry_id.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(ventana_reg, text="Nombre:").grid(row=1, column=0, padx=10, pady=5)
        entry_nom = tk.Entry(ventana_reg)
        entry_nom.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(ventana_reg, text="Precio:").grid(row=2, column=0, padx=10, pady=5)
        entry_pre = tk.Entry(ventana_reg)
        entry_pre.grid(row=2, column=1, padx=10, pady=5)

        tk.Label(ventana_reg, text="Stock inicial:").grid(row=3, column=0, padx=10, pady=5)
        entry_stock = tk.Entry(ventana_reg)
        entry_stock.grid(row=3, column=1, padx=10, pady=5)

        tk.Label(ventana_reg, text="Tipo:").grid(row=4, column=0, padx=10, pady=5)
        combo_tipo = ttk.Combobox(ventana_reg, values=["Pan", "Bebida"], state="readonly")
        combo_tipo.grid(row=4, column=1, padx=10, pady=5)
        combo_tipo.current(0)

        def guardar():
            try:
                nom = entry_nom.get().strip()
                tipo = combo_tipo.get()

                if not entry_id.get() or not nom or not entry_pre.get() or not entry_stock.get():
                    messagebox.showerror("Error", "Todos los campos son obligatorios.")
                    return

                id_p = int(entry_id.get())
                pre = float(entry_pre.get())
                cant = int(entry_stock.get())

                if pre <= 0 or cant < 0:
                    messagebox.showerror("Error", "El precio debe ser mayor a 0 y la cantidad no puede ser negativa.")
                    return

                msj = self.ctrl_prod.registrar_nuevo_producto(id_p, nom, pre, cant, tipo)
                messagebox.showinfo("Éxito", msj)
                self.actualizar_lista_productos()
                ventana_reg.destroy()
            except ValueError:
                messagebox.showerror("Error", "Por favor ingrese números válidos en ID, Precio y Stock.")

        tk.Button(ventana_reg, text="Guardar", command=guardar).grid(row=5, column=0, columnspan=2, pady=10)

    def mostrar_ventas(self):
        ticket_id = simpledialog.askinteger("Nueva Venta", "Ingrese el número de ticket:")
        if ticket_id is None:
            return

        venta_actual = self.ctrl_ventas.crear_venta(ticket_id)

        ventana_venta = tk.Toplevel(self.root)
        ventana_venta.title(f"Venta - Ticket #{ticket_id}")
        ventana_venta.geometry("400x320")

        tk.Label(ventana_venta, text="Agregar Productos", font=("Arial", 12, "bold")).pack(pady=10)

        frame_agregar = tk.Frame(ventana_venta)
        frame_agregar.pack(pady=10)

        tk.Label(frame_agregar, text="ID del producto:").grid(row=0, column=0, padx=5)
        entry_id_prod = tk.Entry(frame_agregar, width=10)
        entry_id_prod.grid(row=0, column=1, padx=5)

        tk.Label(frame_agregar, text="Cantidad:").grid(row=0, column=2, padx=5)
        entry_cant = tk.Entry(frame_agregar, width=10)
        entry_cant.grid(row=0, column=3, padx=5)

        lista_items = tk.Listbox(ventana_venta, width=50, height=8)
        lista_items.pack(pady=10)

        def agregar_item():
            try:
                if not entry_id_prod.get() or not entry_cant.get():
                    messagebox.showerror("Error", "Por favor complete el ID y la cantidad.")
                    return
                
                id_p = int(entry_id_prod.get())
                cantidad = int(entry_cant.get())
                
                if cantidad <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser mayor a cero.")
                    return
                
                exito, mensaje = self.ctrl_ventas.agregar_producto_a_venta(venta_actual, id_p, cantidad)
                if exito:
                    lista_items.insert(tk.END, f"{mensaje}")
                    entry_id_prod.delete(0, tk.END)
                    entry_cant.delete(0, tk.END)
                else:
                    messagebox.showerror("Error", mensaje)
            except ValueError:
                messagebox.showerror("Error", "ID o cantidad no válidos.")

        tk.Button(frame_agregar, text="Agregar", command=agregar_item).grid(row=0, column=4, padx=5)

        def finalizar():
            if venta_actual.items:
                self.ctrl_ventas.finalizar_venta(venta_actual)
                ticket_window = tk.Toplevel(self.root)
                ticket_window.title("Ticket")
                ticket_window.geometry("300x200")
                text_ticket = tk.Text(ticket_window, width=40, height=10)
                text_ticket.pack()
                ticket_str = f"Ticket #{venta_actual.id_venta} | Fecha: {venta_actual.fecha.strftime('%d/%m/%Y %H:%M')}\n"
                for p, cant, sub in venta_actual.items:
                    ticket_str += f"{p.nombre} x{cant} ... ${sub}\n"
                ticket_str += f"TOTAL: ${venta_actual.total}"
                text_ticket.insert(tk.END, ticket_str)
                text_ticket.config(state=tk.DISABLED)
                ventana_venta.destroy()
            else:
                messagebox.showinfo("Venta Cancelada", "No se agregaron productos.")

        tk.Button(ventana_venta, text="Finalizar Venta", command=finalizar).pack(pady=10)

    def mostrar_compras(self):
        ventana_compra = tk.Toplevel(self.root)
        ventana_compra.title("Registro de Compras")
        ventana_compra.geometry("320x220")

        tk.Label(ventana_compra, text="Nombre del proveedor:").grid(row=0, column=0, padx=10, pady=5)
        entry_prov = tk.Entry(ventana_compra)
        entry_prov.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(ventana_compra, text="Insumo comprado:").grid(row=1, column=0, padx=10, pady=5)
        entry_insumo = tk.Entry(ventana_compra)
        entry_insumo.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(ventana_compra, text="Costo total:").grid(row=2, column=0, padx=10, pady=5)
        entry_costo = tk.Entry(ventana_compra)
        entry_costo.grid(row=2, column=1, padx=10, pady=5)

        def guardar_compra():
            try:
                prov = entry_prov.get().strip()
                item = entry_insumo.get().strip()
                
                if not prov or not item or not entry_costo.get():
                    messagebox.showerror("Error", "Todos los campos de la compra son obligatorios.")
                    return
                
                costo = float(entry_costo.get())
                if costo <= 0:
                    messagebox.showerror("Error", "El costo debe ser mayor a cero.")
                    return
                
                id_compra = len(self.ctrl_compras.historial_compras) + 1
                msj = self.ctrl_compras.registrar_compra_insumos(id_compra, prov, [(item, costo)])
                messagebox.showinfo("Éxito", msj)
                ventana_compra.destroy()
            except ValueError:
                messagebox.showerror("Error", "Costo debe ser un número válido.")

        tk.Button(ventana_compra, text="Registrar", command=guardar_compra).grid(row=3, column=0, columnspan=2, pady=10)

    def exportar_datos(self):
        try:
            ventas = self.ctrl_ventas.obtener_lista_todas_las_ventas()
            productos = self.ctrl_prod.obtener_lista_productos()
            compras = self.ctrl_compras.obtener_lista_compras()

            resultado = guardar_datos_excel(ventas, productos, compras)
            messagebox.showinfo("Exportación", f"Datos exportados correctamente a: {resultado}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")
            