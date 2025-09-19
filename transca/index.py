import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import math
import datetime

class TorniqueteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚇 Torniquete Inteligente")
        self.root.geometry("700x520")
        self.bg = "#eef6fb"
        self.root.configure(bg=self.bg)

        # ====== LÓGICA ======
        self.cards = {"TARJ01": 10000}      # tarjetas: id -> balance
        self.current_card = "TARJ01"
        self.tarifa = 2000
        self.abierto = False
        self.angulo_actual = 0
        self.animando = False
        self.pases = 0
        self.history = []  # lista de strings con eventos

        # ====== MENÚ DE OPCIONES ======
        menu_bar = tk.Menu(root)
        ops_menu = tk.Menu(menu_bar, tearoff=0)
        ops_menu.add_command(label="Recargar tarjeta", command=self.recargar_tarjeta)
        ops_menu.add_command(label="Nueva tarjeta", command=self.nueva_tarjeta)
        ops_menu.add_command(label="Eliminar tarjeta", command=self.eliminar_tarjeta)
        ops_menu.add_separator()
        ops_menu.add_command(label="Ajustar tarifa", command=self.ajustar_tarifa)
        ops_menu.add_command(label="Reiniciar contador e historial", command=self.reiniciar_contador)
        menu_bar.add_cascade(label="Opciones", menu=ops_menu)
        root.config(menu=menu_bar)

        # ====== CABECERA (selector de tarjeta + datos) ======
        top = tk.Frame(root, bg=self.bg)
        top.pack(fill="x", pady=(10,0), padx=12)

        tk.Label(top, text="Tarjeta:", bg=self.bg).pack(side="left")
        self.card_var = tk.StringVar(value=self.current_card)
        self.card_cb = ttk.Combobox(top, textvariable=self.card_var, state="readonly", width=12)
        self.card_cb.pack(side="left", padx=(6,12))
        self.update_card_menu()
        self.card_cb.bind("<<ComboboxSelected>>", lambda e: self.on_card_selected())

        self.saldo_label = tk.Label(top, text="", bg=self.bg, font=("Arial", 12, "bold"))
        self.saldo_label.pack(side="left", padx=(6,20))

        self.tarifa_label = tk.Label(top, text=f"Tarifa: ${self.tarifa}", bg=self.bg)
        self.tarifa_label.pack(side="left", padx=(6,20))

        self.pases_label = tk.Label(top, text=f"Pases: {self.pases}", bg=self.bg, font=("Arial", 11))
        self.pases_label.pack(side="right", padx=8)

        # ====== CANVAS (torniquete + animación persona) ======
        self.canvas = tk.Canvas(root, width=360, height=360, bg="white", highlightthickness=1, highlightbackground="#ccc")
        self.canvas.pack(side="left", padx=12, pady=12)

        # base visual
        self.cx, self.cy = 180, 180
        self.radio = 110
        self.canvas.create_oval(self.cx-28, self.cy-28, self.cx+28, self.cy+28, fill="#555", outline="")

        # dibujar las barras (ids)
        self.barras = []
        self.dibujar_barras()

        # persona id
        self.person_id = None

        # ====== PANEL DERECHA (botones + historial) ======
        right = tk.Frame(root, bg=self.bg)
        right.pack(side="left", fill="both", expand=True, padx=(0,12), pady=12)

        # estado
        self.estado_label = tk.Label(right, text="Torniquete cerrado ❌", bg=self.bg, fg="red", font=("Arial", 14, "bold"))
        self.estado_label.pack(pady=(0,6))

        # botones
        btn_frame = tk.Frame(right, bg=self.bg)
        btn_frame.pack(pady=6)
        tk.Button(btn_frame, text="💳 Pasar tarjeta", width=16, bg="#4CAF50", fg="white", command=self.pagar).grid(row=0, column=0, padx=6, pady=6)
        tk.Button(btn_frame, text="🚶 Cruzar", width=12, bg="#2196F3", fg="white", command=self.cruzar).grid(row=0, column=1, padx=6, pady=6)
        tk.Button(btn_frame, text="🔁 Recargar +$2000", width=16, bg="#FFA000", fg="white", command=lambda: self.recargar_cantidad(2000)).grid(row=1, column=0, padx=6, pady=6)
        tk.Button(btn_frame, text="ℹ️ Ver saldo", width=12, bg="#9E9E9E", fg="white", command=self.mostrar_saldo).grid(row=1, column=1, padx=6, pady=6)

        # historial label + listbox
        tk.Label(right, text="Historial (últimos eventos):", bg=self.bg).pack(anchor="w", pady=(8,0))
        self.hist_box = tk.Listbox(right, height=10)
        self.hist_box.pack(fill="both", expand=True, pady=(4,0))
        self.hist_scroll = tk.Scrollbar(self.hist_box, orient="vertical", command=self.hist_box.yview)
        self.hist_box.config(yscrollcommand=self.hist_scroll.set)

        # ayuda
        tk.Label(right, text="Consejos:\n- No puedes pagar dos veces sin cruzar.\n- Usa Opciones → Ajustar tarifa/crear tarjetas.", bg=self.bg, justify="left").pack(anchor="w", pady=(8,0))

        # inicializar UI
        self.update_ui()

    # ====== UTILIDADES UI / DATOS ======
    def update_card_menu(self):
        vals = list(self.cards.keys())
        self.card_cb['values'] = vals
        if self.current_card not in self.cards:
            self.current_card = vals[0] if vals else None
        self.card_var.set(self.current_card)

    def on_card_selected(self):
        sel = self.card_var.get()
        if sel in self.cards:
            self.current_card = sel
            self.update_ui()

    def update_ui(self):
        bal = self.cards.get(self.current_card, 0)
        self.saldo_label.config(text=f"Saldo: ${bal}")
        self.tarifa_label.config(text=f"Tarifa: ${self.tarifa}")
        self.pases_label.config(text=f"Pases: {self.pases}")
        self.estado_label.config(text=("Torniquete abierto ✅" if self.abierto else "Torniquete cerrado ❌"),
                                 fg=("green" if self.abierto else "red"))
        self.dibujar_barras()
        self.update_history_box()

    def record_event(self, text):
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        entry = f"[{ts}] {text}"
        self.history.insert(0, entry)
        # limitar historial a 200 items para no crecer indefinidamente
        if len(self.history) > 200:
            self.history = self.history[:200]
        self.update_history_box()

    def update_history_box(self):
        self.hist_box.delete(0, tk.END)
        for item in self.history[:100]:
            self.hist_box.insert(tk.END, item)

    # ====== DIBUJO Y ANIMACIÓN ======
    def dibujar_barras(self):
        # borra y redibuja barras según ángulo actual
        for b in self.barras:
            try:
                self.canvas.delete(b)
            except:
                pass
        self.barras.clear()
        color = "#2E7D32" if self.abierto else "#37474F"
        for i in range(3):
            ang = self.angulo_actual + i * 120
            rad = math.radians(ang)
            x2 = self.cx + (self.radio - 20) * math.cos(rad)
            y2 = self.cy + (self.radio - 20) * math.sin(rad)
            b = self.canvas.create_line(self.cx, self.cy, x2, y2, width=18, fill=color, capstyle="round")
            self.barras.append(b)

    def animar_angulo(self, destino, paso_deg=5, intervalo=18, on_complete=None):
        if self.animando:
            return
        self.animando = True
        def step():
            nonlocal destino, paso_deg
            if abs(self.angulo_actual - destino) <= abs(paso_deg):
                self.angulo_actual = destino
                self.dibujar_barras()
                self.animando = False
                if on_complete:
                    on_complete()
                return
            # mover en dirección adecuada
            if destino > self.angulo_actual:
                self.angulo_actual += paso_deg
            else:
                self.angulo_actual -= paso_deg
            self.dibujar_barras()
            self.root.after(intervalo, step)
        step()

    # ====== FUNCIONALIDAD PRINCIPAL ======
    def pagar(self):
        if self.animando:
            return
        if self.abierto:
            messagebox.showwarning("Aviso", "Ya pagaste: primero cruza el torniquete.")
            return
        bal = self.cards.get(self.current_card, 0)
        if bal < self.tarifa:
            messagebox.showerror("Saldo insuficiente", "No tienes saldo suficiente. Recarga la tarjeta.")
            return
        # descontar
        self.cards[self.current_card] = bal - self.tarifa
        self.record_event(f"Pago tarjeta {self.current_card}: -${self.tarifa} (saldo ${self.cards[self.current_card]})")
        # abrir: animar a 90 grados
        def on_opened():
            self.abierto = True
            self.update_ui()
        self.animar_angulo(90, paso_deg=6, intervalo=15, on_complete=on_opened)
        self.update_ui()

    def cruzar(self):
        if self.animando:
            return
        if not self.abierto:
            messagebox.showwarning("Aviso", "No puedes cruzar: primero paga la tarifa.")
            return
        # animar persona cruzando
        self.animar_persona(self._after_person_crossed)

    def _after_person_crossed(self):
        # cuando la persona termina de cruzar, cerramos el torniquete y contabilizamos
        def after_close():
            self.abierto = False
            self.pases += 1
            self.record_event(f"Cruce completado (tarjeta {self.current_card}). Total pases: {self.pases}")
            self.update_ui()
        # animar cierre
        self.animar_angulo(0, paso_deg=6, intervalo=15, on_complete=after_close)

    def animar_persona(self, on_complete=None):
        if self.animando:
            return
        self.animando = True
        start_x = self.cx - self.radio - 30
        end_x = self.cx + self.radio + 30
        y = self.cy
        r = 10
        # crear persona
        if self.person_id:
            try:
                self.canvas.delete(self.person_id)
            except:
                pass
        self.person_id = self.canvas.create_oval(start_x-r, y-r, start_x+r, y+r, fill="#2E86AB", outline="")
        steps = 40
        dx = (end_x - start_x) / steps
        step_i = 0
        def mover():
            nonlocal step_i
            if step_i < steps:
                self.canvas.move(self.person_id, dx, 0)
                step_i += 1
                self.root.after(15, mover)
            else:
                try:
                    self.canvas.delete(self.person_id)
                except:
                    pass
                self.person_id = None
                self.animando = False
                if on_complete:
                    on_complete()
        mover()

    # ====== OPCIONES (menu) ======
    def recargar_tarjeta(self):
        if self.animando:
            return
        monto = simpledialog.askinteger("Recargar", "Monto a recargar:", minvalue=1)
        if monto:
            self.cards[self.current_card] = self.cards.get(self.current_card, 0) + monto
            self.record_event(f"Recarga {self.current_card}: +${monto} (saldo ${self.cards[self.current_card]})")
            self.update_ui()

    def recargar_cantidad(self, monto):
        # recarga rápida desde botón
        if self.animando:
            return
        self.cards[self.current_card] = self.cards.get(self.current_card, 0) + monto
        self.record_event(f"Recarga rápida {self.current_card}: +${monto} (saldo ${self.cards[self.current_card]})")
        self.update_ui()

    def nueva_tarjeta(self):
        if self.animando:
            return
        tid = simpledialog.askstring("Nueva tarjeta", "ID tarjeta (ej: TARJ02):")
        if not tid:
            return
        if tid in self.cards:
            messagebox.showerror("Error", "Esa tarjeta ya existe.")
            return
        init = simpledialog.askinteger("Saldo inicial", "Saldo inicial:", initialvalue=10000, minvalue=0)
        self.cards[tid] = init if init is not None else 10000
        self.current_card = tid
        self.update_card_menu()
        self.record_event(f"Tarjeta creada {tid} (saldo ${self.cards[tid]})")
        self.update_ui()

    def eliminar_tarjeta(self):
        if self.animando:
            return
        if len(self.cards) <= 1:
            messagebox.showerror("Error", "No se puede eliminar la última tarjeta.")
            return
        sel = self.card_var.get()
        if not sel or sel not in self.cards:
            messagebox.showerror("Error", "Selecciona una tarjeta válida para eliminar.")
            return
        if messagebox.askyesno("Confirmar", f"Eliminar tarjeta {sel}?"):
            del self.cards[sel]
            self.current_card = list(self.cards.keys())[0]
            self.update_card_menu()
            self.record_event(f"Tarjeta eliminada {sel}")
            self.update_ui()

    def ajustar_tarifa(self):
        if self.animando:
            return
        nueva = simpledialog.askinteger("Ajustar tarifa", "Nueva tarifa:", initialvalue=self.tarifa, minvalue=0)
        if nueva is not None:
            self.tarifa = nueva
            self.record_event(f"Tarifa ajustada a ${self.tarifa}")
            self.update_ui()

    def reiniciar_contador(self):
        if messagebox.askyesno("Reiniciar", "Reiniciar contador de pases e historial?"):
            self.pases = 0
            self.history.clear()
            self.record_event("Sistema reiniciado (contador e historial limpiados)")
            self.update_ui()

    def mostrar_saldo(self):
        bal = self.cards.get(self.current_card, 0)
        messagebox.showinfo("Saldo tarjeta", f"Tarjeta {self.current_card}\nSaldo: ${bal}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TorniqueteApp(root)
    root.mainloop()
