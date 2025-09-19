import tkinter as tk
from tkinter import messagebox, simpledialog
import datetime

# ============================
# BASES DE DATOS EN MEMORIA
# ============================
cajeros = {
    "admin": {"nombre": "Administrador", "clave": "1234", "rol": "admin", "descuento": 10},
    "cj001": {"nombre": "Pedro López", "clave": "0000", "rol": "cajero", "descuento": 5}
}

clientes = {}
productos = {
    "P001": {"nombre": "Manzana", "precio": 1000},
    "P002": {"nombre": "Pan", "precio": 1500},
    "P003": {"nombre": "Leche", "precio": 3000},
    "P004": {"nombre": "Huevos", "precio": 1200}
}

ventas = []

# ============================
# APP TKINTER
# ============================

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Tienda AquaByte")
        self.root.geometry("450x450")
        self.root.resizable(False, False)
        self.usuario_actual = None
        self.rol = None
        self.carrito = []
        self.cliente_actual = None
        self.login_screen()

    # -------------------------
    # LOGIN
    # -------------------------
    def login_screen(self):
        self.clear_window()
        frame = tk.Frame(self.root, padx=30, pady=30)
        frame.pack(expand=True)

        tk.Label(frame, text="Tienda AquaByte", font=("Arial", 16, "bold")).pack(pady=(0, 20))
        tk.Label(frame, text="Usuario:", font=("Arial", 12)).pack(anchor="w")
        self.usuario_entry = tk.Entry(frame, font=("Arial", 12))
        self.usuario_entry.pack(fill="x", pady=(0,10))
        tk.Label(frame, text="Clave:", font=("Arial", 12)).pack(anchor="w")
        self.clave_entry = tk.Entry(frame, show="*", font=("Arial", 12))
        self.clave_entry.pack(fill="x", pady=(0,20))
        tk.Button(frame, text="Entrar", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=self.login).pack(fill="x")

    def login(self):
        usuario = self.usuario_entry.get()
        clave = self.clave_entry.get()
        if usuario in cajeros and cajeros[usuario]["clave"] == clave:
            self.usuario_actual = usuario
            self.rol = cajeros[usuario]["rol"]
            messagebox.showinfo("Login", f"Bienvenido {cajeros[usuario]['nombre']} ({self.rol})")
            self.main_menu()
        else:
            messagebox.showerror("Error", "Usuario o clave incorrectos")

    # -------------------------
    # UTILIDADES
    # -------------------------
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # -------------------------
    # MENÚ PRINCIPAL
    # -------------------------
    def main_menu(self):
        self.clear_window()
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True, fill="both")

        tk.Label(frame, text=f"Usuario: {self.usuario_actual} - Rol: {self.rol}", font=("Arial", 12, "bold")).pack(pady=(0, 20))

        if self.rol == "admin":
            tk.Button(frame, text="Gestionar Cajeros", font=("Arial", 12), command=self.gestion_cajeros).pack(fill='x', pady=5)
            tk.Button(frame, text="Gestionar Productos", font=("Arial", 12), command=self.gestion_productos).pack(fill='x', pady=5)
            tk.Button(frame, text="Consultar Ventas", font=("Arial", 12), command=self.consultar_ventas).pack(fill='x', pady=5)

        tk.Button(frame, text="Nueva Venta", font=("Arial", 12), bg="#2196F3", fg="white", command=self.nueva_venta).pack(fill='x', pady=5)
        tk.Button(frame, text="Cambiar Usuario", font=("Arial", 12), command=self.login_screen).pack(fill='x', pady=5)
        tk.Button(frame, text="Salir", font=("Arial", 12), bg="#f44336", fg="white", command=self.root.quit).pack(fill='x', pady=5)

    # ===========================
    # GESTIÓN DE CAJEROS
    # ===========================
    def gestion_cajeros(self):
        self.clear_window()
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True, fill="both")
        tk.Label(frame, text="Gestión de Cajeros", font=("Arial", 14, "bold")).pack(pady=(0,20))

        tk.Button(frame, text="Crear Cajero", font=("Arial", 12), command=self.crear_cajero).pack(fill='x', pady=5)
        tk.Button(frame, text="Modificar Cajero", font=("Arial", 12), command=self.modificar_cajero).pack(fill='x', pady=5)
        tk.Button(frame, text="Eliminar Cajero", font=("Arial", 12), command=self.eliminar_cajero).pack(fill='x', pady=5)
        tk.Button(frame, text="Volver", font=("Arial", 12), bg="#607D8B", fg="white", command=self.main_menu).pack(fill='x', pady=20)

    def crear_cajero(self):
        usuario = simpledialog.askstring("Crear Cajero", "Usuario:")
        if not usuario or usuario in cajeros:
            messagebox.showerror("Error", "Usuario inválido o ya existe.")
            return
        nombre = simpledialog.askstring("Crear Cajero", "Nombre:")
        clave = simpledialog.askstring("Crear Cajero", "Clave:")
        descuento = simpledialog.askfloat("Crear Cajero", "Descuento (%):", minvalue=0, maxvalue=100)
        rol = simpledialog.askstring("Crear Cajero", "Rol (admin/cajero):").lower()
        if rol not in ("admin", "cajero"):
            rol = "cajero"
        cajeros[usuario] = {"nombre": nombre, "clave": clave, "rol": rol, "descuento": descuento}
        messagebox.showinfo("Éxito", f"Cajero {nombre} creado.")

    def modificar_cajero(self):
        usuario = simpledialog.askstring("Modificar Cajero", "Usuario a modificar:")
        if usuario not in cajeros:
            messagebox.showerror("Error", "Cajero no encontrado.")
            return
        nombre = simpledialog.askstring("Modificar Cajero", f"Nuevo nombre (actual: {cajeros[usuario]['nombre']}):")
        clave = simpledialog.askstring("Modificar Cajero", f"Nueva clave (actual: {cajeros[usuario]['clave']}):")
        descuento = simpledialog.askfloat("Modificar Cajero", f"Nuevo descuento (%) (actual: {cajeros[usuario]['descuento']}):")
        rol = simpledialog.askstring("Modificar Cajero", f"Nuevo rol (admin/cajero) (actual: {cajeros[usuario]['rol']}):").lower()
        if rol not in ("admin", "cajero"):
            rol = cajeros[usuario]['rol']
        cajeros[usuario] = {"nombre": nombre, "clave": clave, "rol": rol, "descuento": descuento}
        messagebox.showinfo("Éxito", f"Cajero {nombre} modificado.")

    def eliminar_cajero(self):
        usuario = simpledialog.askstring("Eliminar Cajero", "Usuario a eliminar:")
        if usuario not in cajeros:
            messagebox.showerror("Error", "Cajero no encontrado.")
            return
        if usuario == "admin":
            messagebox.showerror("Error", "No se puede eliminar al administrador principal.")
            return
        del cajeros[usuario]
        messagebox.showinfo("Éxito", f"Cajero {usuario} eliminado.")

    # ===========================
    # GESTIÓN DE PRODUCTOS
    # ===========================
    def gestion_productos(self):
        self.clear_window()
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(expand=True, fill="both")
        tk.Label(frame, text="Gestión de Productos", font=("Arial", 14, "bold")).pack(pady=(0,20))

        tk.Button(frame, text="Agregar Producto", font=("Arial", 12), command=self.agregar_producto).pack(fill='x', pady=5)
        tk.Button(frame, text="Modificar Producto", font=("Arial", 12), command=self.modificar_producto).pack(fill='x', pady=5)
        tk.Button(frame, text="Eliminar Producto", font=("Arial", 12), command=self.eliminar_producto).pack(fill='x', pady=5)
        tk.Button(frame, text="Volver", font=("Arial", 12), bg="#607D8B", fg="white", command=self.main_menu).pack(fill='x', pady=20)

    def agregar_producto(self):
        codigo = simpledialog.askstring("Agregar Producto", "Código:")
        if not codigo or codigo.upper() in productos:
            messagebox.showerror("Error", "Código inválido o ya existe.")
            return
        nombre = simpledialog.askstring("Agregar Producto", "Nombre:")
        precio = simpledialog.askfloat("Agregar Producto", "Precio:")
        productos[codigo.upper()] = {"nombre": nombre, "precio": precio}
        messagebox.showinfo("Éxito", f"Producto {nombre} agregado.")

    def modificar_producto(self):
        codigo = simpledialog.askstring("Modificar Producto", "Código:")
        if not codigo or codigo.upper() not in productos:
            messagebox.showerror("Error", "Producto no encontrado.")
            return
        nombre = simpledialog.askstring("Modificar Producto", f"Nuevo nombre (actual: {productos[codigo.upper()]['nombre']}):")
        precio = simpledialog.askfloat("Modificar Producto", f"Nuevo precio (actual: {productos[codigo.upper()]['precio']}):")
        productos[codigo.upper()] = {"nombre": nombre, "precio": precio}
        messagebox.showinfo("Éxito", f"Producto {nombre} modificado.")

    def eliminar_producto(self):
        codigo = simpledialog.askstring("Eliminar Producto", "Código:")
        if not codigo or codigo.upper() not in productos:
            messagebox.showerror("Error", "Producto no encontrado.")
            return
        del productos[codigo.upper()]
        messagebox.showinfo("Éxito", f"Producto {codigo.upper()} eliminado.")

    # ===========================
    # VENTAS
    # ===========================
    def nueva_venta(self):
        id_cliente = simpledialog.askstring("Cliente", "Identificación del cliente:")
        if id_cliente in clientes:
            self.cliente_actual = clientes[id_cliente]
            messagebox.showinfo("Cliente", f"Cliente encontrado: {self.cliente_actual['nombre']}")
        else:
            nombre = simpledialog.askstring("Cliente nuevo", "Nombre del cliente:")
            self.cliente_actual = {"nombre": nombre, "tarjeta": None}
            clientes[id_cliente] = self.cliente_actual
            messagebox.showinfo("Cliente", f"Cliente {nombre} registrado.")

        self.carrito = []
        self.agregar_productos_venta()

    def agregar_productos_venta(self):
        while True:
            codigo = simpledialog.askstring("Producto", "Código del producto (o 'fin' para terminar):")
            if not codigo or codigo.lower() == "fin":
                break
            codigo = codigo.upper()
            if codigo in productos:
                self.carrito.append(productos[codigo])
                messagebox.showinfo("Producto", f"{productos[codigo]['nombre']} agregado.")
            else:
                messagebox.showerror("Error", "Producto no encontrado.")
        if not self.carrito:
            messagebox.showwarning("Venta", "No se agregaron productos.")
            return
        self.mostrar_carrito()

    def mostrar_carrito(self):
        texto = "Productos en carrito:\n"
        total = 0
        for i, p in enumerate(self.carrito, 1):
            texto += f"{i}. {p['nombre']} - ${p['precio']}\n"
            total += p['precio']
        texto += f"\nTotal sin descuento: ${total}"

        descuento = cajeros[self.usuario_actual]["descuento"]
        total_desc = total * (1 - descuento / 100)
        texto += f"\nDescuento ({descuento}%): -${total - total_desc:.2f}"
        texto += f"\nTotal a pagar: ${total_desc:.2f}"

        if messagebox.askyesno("Confirmar Venta", texto + "\n\n¿Confirmar venta?"):
            self.procesar_pago(total, descuento)
        else:
            messagebox.showinfo("Venta", "Venta cancelada.")

    def procesar_pago(self, total, descuento):
        total_desc = total * (1 - descuento / 100)
        forma_pago = simpledialog.askstring("Pago", "Forma de pago (efectivo/tarjeta):")
        if forma_pago is None:
            messagebox.showwarning("Pago", "Pago cancelado.")
            return

        forma_pago = forma_pago.lower()
        cliente = self.cliente_actual

        if forma_pago == "tarjeta":
            if cliente["tarjeta"] is None:
                saldo = simpledialog.askfloat("Tarjeta", "Saldo inicial de la tarjeta:")
                cliente["tarjeta"] = saldo

            if cliente["tarjeta"] >= total_desc:
                cliente["tarjeta"] -= total_desc
                messagebox.showinfo("Pago", "Pago con tarjeta aprobado.")
                self.guardar_venta(total_desc)
            else:
                if messagebox.askyesno("Pago", "Saldo insuficiente. ¿Desea recargar saldo?"):
                    recarga = simpledialog.askfloat("Recarga", "Monto a recargar:")
                    cliente["tarjeta"] += recarga
                    self.procesar_pago(total, descuento)
                else:
                    messagebox.showinfo("Pago", "Pago cancelado.")
        elif forma_pago == "efectivo":
            messagebox.showinfo("Pago", "Pago en efectivo realizado.")
            self.guardar_venta(total_desc)
        else:
            messagebox.showerror("Pago", "Forma de pago no válida.")

    def guardar_venta(self, total_desc):
        ventas.append({
            "cajero": self.usuario_actual,
            "total": total_desc,
            "fecha": datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        })
        self.imprimir_factura(total_desc)

    def imprimir_factura(self, total_desc):
        texto = "===== FACTURA =====\n"
        texto += "📍 Tienda Python Market\n"
        texto += "📧 contacto@pythonmarket.com\n"
        texto += f"📅 Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
        texto += f"Cajero: {cajeros[self.usuario_actual]['nombre']} (Descuento: {cajeros[self.usuario_actual]['descuento']}%)\n"

        id_cliente = None
        for k, v in clientes.items():
            if v == self.cliente_actual:
                id_cliente = k
                break
        texto += f"Cliente: {self.cliente_actual['nombre']} - ID: {id_cliente}\n\n"

        texto += "Productos:\n"
        total = 0
        for p in self.carrito:
            texto += f"- {p['nombre']} ${p['precio']}\n"
            total += p['precio']

        texto += f"\nTotal sin descuento: ${total}\n"
        texto += f"Total con descuento: ${total_desc:.2f}\n"
        texto += "====================\n"

        messagebox.showinfo("Factura", texto)

    # ===========================
    # CONSULTAR VENTAS
    # ===========================
    def consultar_ventas(self):
        usuario = simpledialog.askstring("Consultar Ventas", "Usuario del cajero a consultar:")
        if usuario not in cajeros:
            messagebox.showerror("Error", "Cajero no encontrado.")
            return

        ventas_cajero = [v for v in ventas if v["cajero"] == usuario]

        if not ventas_cajero:
            messagebox.showinfo("Ventas", f"El cajero {cajeros[usuario]['nombre']} no tiene ventas registradas.")
            return

        texto = f"Ventas de {cajeros[usuario]['nombre']}: {len(ventas_cajero)} ventas\n\n"
        total_vendido = 0
        for i, v in enumerate(ventas_cajero, 1):
            texto += f"{i}. Venta - ${v['total']:.2f} ({v['fecha']})\n"
            total_vendido += v["total"]

        texto += f"\nTotal vendido: ${total_vendido:.2f}"
        messagebox.showinfo("Ventas por Cajero", texto)


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
