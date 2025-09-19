import tkinter as tk
from tkinter import ttk, messagebox

class ServitransporteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🚌 Servitransporte")
        self.root.geometry("820x560")
        self.root.configure(bg="#f3f7fb")

        # Rutas: número de estaciones
        self.rutas = {"X104": 8, "T101": 12, "T103": 18}

        # Configuración clara del bus:
        # seats_total = asientos totales (incluye preferenciales), pref_seats = asientos preferenciales, standing = capacidad de pie
        self.bus_config = {
            "Pequeño": {"seats_total": 21, "pref_seats": 6,  "standing": 30},
            "Grande":   {"seats_total": 42, "pref_seats": 12, "standing": 60}
        }

        # Variables UI
        self.tipo_bus = tk.StringVar()
        self.ruta = tk.StringVar()

        self.create_start_screen()

    def clear_window(self):
        for w in self.root.winfo_children():
            w.destroy()

    def create_start_screen(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg="#f3f7fb")
        frame.pack(expand=True)

        tk.Label(frame, text="🚍 Servitransporte", font=("Arial", 22, "bold"), bg="#f3f7fb").pack(pady=12)
        tk.Label(frame, text="Seleccione el tipo de bus:", bg="#f3f7fb", font=("Arial", 11)).pack()
        bus_cb = ttk.Combobox(frame, textvariable=self.tipo_bus, values=list(self.bus_config.keys()), state="readonly", width=18)
        bus_cb.pack(pady=6)

        tk.Label(frame, text="Seleccione la ruta:", bg="#f3f7fb", font=("Arial", 11)).pack()
        ruta_cb = ttk.Combobox(frame, textvariable=self.ruta, values=list(self.rutas.keys()), state="readonly", width=18)
        ruta_cb.pack(pady=6)

        ttk.Button(frame, text="Iniciar recorrido", command=self.start_journey).pack(pady=16)

        tk.Label(frame, text=(
            "Nota: Los pasajeros NORMALES NO pueden ocupar asientos PREFERENCIALES.\n"
            "Los PREFERENCIALES pueden usar asientos normales si no hay preferenciales libres."),
                 bg="#f3f7fb", fg="#333", font=("Arial", 9), justify="center").pack(pady=8)

    def start_journey(self):
        if not self.tipo_bus.get() or not self.ruta.get():
            messagebox.showerror("Error", "Debe seleccionar el tipo de bus y la ruta")
            return

        cfg = self.bus_config[self.tipo_bus.get()]
        self.seats_total = cfg["seats_total"]
        self.pref_seats = cfg["pref_seats"]
        self.standing_cap = cfg["standing"]
        self.normal_seats = self.seats_total - self.pref_seats

        # ocupados
        self.occ_pref = 0
        self.occ_normal = 0
        self.occ_stand = 0

        # estaciones
        self.total_stations = self.rutas[self.ruta.get()]
        self.station_idx = 1

        # historial por estación: lista de dicts {'station':n,'pref':x,'normal':y,'total':z}
        self.station_records = []

        # estación donde se llenó (si ocurre)
        self.filled_station = None

        self.create_journey_screen()

    def create_journey_screen(self):
        self.clear_window()

        # Canvas del recorrido (mostrará las estaciones)
        canvas_w = 760
        canvas_h = 160
        left_margin = 40
        right_margin = 40
        usable_w = canvas_w - left_margin - right_margin
        self.canvas = tk.Canvas(self.root, width=canvas_w, height=canvas_h, bg="#DDEFF9", highlightthickness=0)
        self.canvas.pack(pady=14)

        # 🔹 Texto "Paradas" en cursiva encima de los círculos
        self.canvas.create_text(canvas_w/2, 20, text="Paradas", font=("Arial", 12, "italic"))

        # spacing entre estaciones (si solo 1 estación, colocar en el centro)
        if self.total_stations > 1:
            self.spacing = usable_w / (self.total_stations - 1)
        else:
            self.spacing = 0

        self.station_coords = []
        self.stations = []
        for i in range(self.total_stations):
            x = left_margin + i * self.spacing
            y1, y2 = 55, 85
            oval = self.canvas.create_oval(x-12, y1, x+12, y2, fill="gray", outline="#555")
            self.canvas.create_text(x, y2+16, text=f"{i+1}", font=("Arial", 9))
            self.station_coords.append(x)
            self.stations.append(oval)

        # Panel info y controles
        main_frame = tk.Frame(self.root, bg="#f3f7fb")
        main_frame.pack(fill="both", expand=False, padx=12, pady=8)

        header = tk.Frame(main_frame, bg="#f3f7fb")
        header.pack(fill="x")
        tk.Label(header, text=f"Ruta: {self.ruta.get()}  •  Bus: {self.tipo_bus.get()}",
                 bg="#f3f7fb", font=("Arial", 13, "bold")).pack(side="left")
        self.label_estacion = tk.Label(header, text=f"Estación {self.station_idx}/{self.total_stations}",
                                       bg="#f3f7fb", font=("Arial", 12))
        self.label_estacion.pack(side="right")

        body = tk.Frame(main_frame, bg="#f3f7fb")
        body.pack(fill="x", pady=8)

        left_col = tk.Frame(body, bg="#f3f7fb")
        left_col.pack(side="left", padx=8)

        tk.Label(left_col, text="Pasajeros NORMALES que suben:", bg="#f3f7fb").grid(row=0, column=0, sticky="w")
        self.entry_normales = tk.Entry(left_col, width=10, justify="center")
        self.entry_normales.insert(0, "0")
        self.entry_normales.grid(row=0, column=1, padx=6, pady=4)

        tk.Label(left_col, text="Pasajeros PREFERENCIALES que suben:", bg="#f3f7fb").grid(row=1, column=0, sticky="w")
        self.entry_pref = tk.Entry(left_col, width=10, justify="center")
        self.entry_pref.insert(0, "0")
        self.entry_pref.grid(row=1, column=1, padx=6, pady=4)

        ttk.Button(left_col, text="Procesar subida", command=self.process_passengers).grid(row=2, column=0, columnspan=2, pady=10)

        right_col = tk.Frame(body, bg="#f3f7fb")
        right_col.pack(side="left", padx=20)

        # Estado actual y máximos guía
        self.status_frame = tk.Frame(right_col, bg="#f6f9ff", bd=1, relief="groove", padx=12, pady=8)
        self.status_frame.pack(fill="both")
        self.label_free_pref = tk.Label(self.status_frame, text="", bg="#f6f9ff", anchor="w", justify="left")
        self.label_free_pref.pack(anchor="w")
        self.label_free_norm = tk.Label(self.status_frame, text="", bg="#f6f9ff", anchor="w", justify="left")
        self.label_free_norm.pack(anchor="w")
        self.label_free_stand = tk.Label(self.status_frame, text="", bg="#f6f9ff", anchor="w", justify="left")
        self.label_free_stand.pack(anchor="w")
        self.label_total_onboard = tk.Label(self.status_frame, text="", bg="#f6f9ff", anchor="w", justify="left", font=("Arial", 10, "bold"))
        self.label_total_onboard.pack(anchor="w", pady=(6,0))

        # Nota guía
        self.note_label = tk.Label(main_frame, text="", bg="#f3f7fb", fg="#333", justify="left")
        self.note_label.pack(pady=(6,0), anchor="w", padx=8)

        # Historial breve
        self.hist_label = tk.Label(main_frame, text="", bg="#f3f7fb", justify="left", wraplength=760)
        self.hist_label.pack(pady=(6,0), anchor="w", padx=8)

        # actualizar estados iniciales
        self.update_status_labels()
        self.update_note_label()
        self.update_hist_label()

    def update_status_labels(self):
        free_pref = max(0, self.pref_seats - self.occ_pref)
        free_normal = max(0, self.normal_seats - self.occ_normal)
        free_stand = max(0, self.standing_cap - self.occ_stand)
        total_onboard = self.occ_pref + self.occ_normal + self.occ_stand

        self.label_free_pref.config(text=f"Asientos PREFERENCIALES libres: {free_pref}")
        self.label_free_norm.config(text=f"Asientos NORMALES libres: {free_normal}")
        self.label_free_stand.config(text=f"Espacios de PIE libres: {free_stand}")
        self.label_total_onboard.config(text=f"Total a bordo: {total_onboard}")

    def update_note_label(self):
        free_pref = max(0, self.pref_seats - self.occ_pref)
        free_normal = max(0, self.normal_seats - self.occ_normal)
        free_stand = max(0, self.standing_cap - self.occ_stand)
        max_pref_possible = free_pref + free_normal + free_stand   # preferenciales pueden usar cualquier asiento si falta
        max_normals_possible = free_normal + free_stand            # normales NO pueden usar pref
        note = (f"Máx. preferenciales que entran ahora: {max_pref_possible}    "
                f"Máx. normales que entran ahora: {max_normals_possible}\n"
                "(Recordatorio: normales no pueden ocupar asientos preferenciales.)")
        self.note_label.config(text=note)

    def update_hist_label(self):
        if self.station_records:
            txt = "Historial (estación: total (pref/norm)): " + ", ".join([f"{r['station']}:{r['total']} ({r['pref']}/{r['normal']})" for r in self.station_records])
        else:
            txt = "Aún no hay registros de subidas."
        self.hist_label.config(text=txt)

    def process_passengers(self):
        # leer entradas
        try:
            normales = int(self.entry_normales.get())
            preferenciales = int(self.entry_pref.get())
        except:
            messagebox.showerror("Error", "Ingrese números enteros válidos (0,1,2...)")
            return

        if normales < 0 or preferenciales < 0:
            messagebox.showerror("Error", "Los números no pueden ser negativos")
            return

        # espacios libres antes de simular
        free_pref = max(0, self.pref_seats - self.occ_pref)
        free_normal = max(0, self.normal_seats - self.occ_normal)
        free_stand = max(0, self.standing_cap - self.occ_stand)

        # Simulación de embarque (preferenciales primero: pref -> normal -> pie) y normales (normal -> pie).
        alloc = {
            'pref_pref': 0, 'pref_normal': 0, 'pref_stand': 0,
            'norm_seat': 0, 'norm_stand': 0
        }

        p = preferenciales
        n = normales

        # preferenciales a asientos preferenciales
        can = min(p, free_pref)
        alloc['pref_pref'] = can
        p -= can
        free_pref -= can

        # preferenciales a asientos normales (si aún tienen que sentarse)
        can = min(p, free_normal)
        alloc['pref_normal'] = can
        p -= can
        free_normal -= can

        # preferenciales a pie
        can = min(p, free_stand)
        alloc['pref_stand'] = can
        p -= can
        free_stand -= can

        pref_left = p  # si >0, no caben

        # ahora normales: NO pueden usar asientos preferenciales
        can = min(n, free_normal)
        alloc['norm_seat'] = can
        n -= can
        free_normal -= can

        can = min(n, free_stand)
        alloc['norm_stand'] = can
        n -= can
        free_stand -= can

        norm_left = n  # si >0, no caben

        if pref_left > 0 or norm_left > 0:
            # No aceptar el embarque: dar información clara
            msg_parts = []
            if pref_left > 0:
                msg_parts.append(
                    f"No caben {pref_left} PASAJEROS PREFERENCIALES (espacios libres: preferencial {max(0,self.pref_seats - self.occ_pref)}, "
                    f"normales {max(0,self.normal_seats - self.occ_normal)}, pie {max(0,self.standing_cap - self.occ_stand)})"
                )
            if norm_left > 0:
                msg_parts.append(
                    f"No caben {norm_left} PASAJEROS NORMALES (espacios para normales ahora: asientos normales {max(0,self.normal_seats - self.occ_normal)}, pie {max(0,self.standing_cap - self.occ_stand)})"
                )
            msg = " / ".join(msg_parts)
            messagebox.showerror("Capacidad insuficiente", msg + "\nReduce la cantidad o verifica espacios disponibles.")
            return

        # Si llegamos aquí, todo cabe: aplicar la asignación
        added_pref = alloc['pref_pref'] + alloc['pref_normal'] + alloc['pref_stand']
        added_norm = alloc['norm_seat'] + alloc['norm_stand']

        # actualizar ocupaciones
        self.occ_pref += alloc['pref_pref']
        self.occ_normal += (alloc['pref_normal'] + alloc['norm_seat'])
        self.occ_stand += (alloc['pref_stand'] + alloc['norm_stand'])

        # registrar en historial
        total_subieron = added_pref + added_norm
        self.station_records.append({
            'station': self.station_idx,
            'pref': added_pref,
            'normal': added_norm,
            'total': total_subieron
        })

        # colorear la estación procesada (verde por defecto)
        self.canvas.itemconfig(self.stations[self.station_idx - 1], fill="green")

        # verificar si el bus se llenó exactamente ahora
        if (self.occ_pref == self.pref_seats and
            self.occ_normal == self.normal_seats and
            self.occ_stand == self.standing_cap):
            self.filled_station = self.station_idx
            # marcar esa estación amarilla (sobrescribe el verde)
            self.canvas.itemconfig(self.stations[self.station_idx - 1], fill="yellow")
            # actualizar estados y abrir pantalla final
            self.update_status_labels()
            self.update_note_label()
            self.update_hist_label()
            self.show_final(full=True)
            return

        # si no se llenó, avanzar estación
        self.station_idx += 1

        # actualizar labels y estados
        self.update_status_labels()
        self.update_note_label()
        self.update_hist_label()

        # Reiniciar entradas en "0"
        self.entry_normales.delete(0, tk.END)
        self.entry_normales.insert(0, "0")
        self.entry_pref.delete(0, tk.END)
        self.entry_pref.insert(0, "0")

        if self.station_idx > self.total_stations:
            self.show_final(full=False)
        else:
            self.label_estacion.config(text=f"Estación {self.station_idx}/{self.total_stations}")

    def show_final(self, full):
        # construir pantalla final pero también mostrar el mapa de estaciones con colores finales
        self.clear_window()
        frame = tk.Frame(self.root, bg="#ffffff", bd=1, relief="solid")
        frame.place(relx=0.03, rely=0.03, relwidth=0.94, relheight=0.94)

        header = tk.Frame(frame, bg="#fff7e6")
        header.pack(fill="x")
        if full:
            tk.Label(header, text=f"🚨 El bus se llenó en la estación {self.filled_station}",
                     bg="#fff7e6", font=("Arial", 13, "bold"), fg="darkred").pack(padx=10, pady=12)
        else:
            tk.Label(header, text="✅ Recorrido finalizó (no se llenó el bus)",
                     bg="#fff7e6", font=("Arial", 13, "bold"), fg="darkgreen").pack(padx=10, pady=12)

        body = tk.Frame(frame, bg="#ffffff")
        body.pack(padx=16, pady=10, fill="both", expand=True)

        # canvas resumen (estaciones coloreadas)
        canvas_w = 720
        canvas_h = 120
        left_margin = 40
        right_margin = 40
        usable_w = canvas_w - left_margin - right_margin
        c = tk.Canvas(body, width=canvas_w, height=canvas_h, bg="#DDEFF9", highlightthickness=0)
        c.pack(pady=6)

        # 🔹 Texto "Paradas" en cursiva encima del resumen
        c.create_text(canvas_w/2, 15, text="Paradas", font=("Arial", 12, "italic"))

        if self.total_stations > 1:
            spacing = usable_w / (self.total_stations - 1)
        else:
            spacing = 0

        processed_stations = {r['station'] for r in self.station_records}
        for i in range(self.total_stations):
            x = left_margin + i * spacing
            y1, y2 = 30, 60
            idx = i + 1
            if self.filled_station is not None and idx == self.filled_station:
                color = "yellow"
            elif idx in processed_stations:
                color = "green"
            else:
                color = "gray"
            c.create_oval(x-12, y1, x+12, y2, fill=color, outline="#555")
            c.create_text(x, y2+14, text=f"{idx}", font=("Arial", 9))

        # resumen textual
        tk.Label(body, text=f"Resumen final:", font=("Arial", 11, "bold"), bg="#ffffff").pack(anchor="w", pady=(6,0))
        tk.Label(body, text=f"Asientos preferenciales ocupados: {self.occ_pref} / {self.pref_seats}", bg="#ffffff").pack(anchor="w")
        tk.Label(body, text=f"Asientos normales ocupados:       {self.occ_normal} / {self.normal_seats}", bg="#ffffff").pack(anchor="w")
        tk.Label(body, text=f"Personas de pie:                 {self.occ_stand} / {self.standing_cap}", bg="#ffffff").pack(anchor="w")
        tk.Label(body, text=f"Total a bordo:                   {self.occ_pref + self.occ_normal + self.occ_stand}", bg="#ffffff", font=("Arial", 10, "bold")).pack(anchor="w", pady=(6,8))

        # estación con más y con menos subidas (entre las estaciones donde registramos embarques)
        if self.station_records:
            max_r = max(self.station_records, key=lambda r: r['total'])
            min_r = min(self.station_records, key=lambda r: r['total'])
            tk.Label(body, text=f"📈 Más subieron en estación {max_r['station']}: {max_r['total']} (pref {max_r['pref']}, norm {max_r['normal']})", bg="#ffffff").pack(anchor="w", pady=2)
            tk.Label(body, text=f"📉 Menos subieron en estación {min_r['station']}: {min_r['total']} (pref {min_r['pref']}, norm {min_r['normal']})", bg="#ffffff").pack(anchor="w", pady=2)
        else:
            tk.Label(body, text="No hubo subidas registradas.", bg="#ffffff").pack(anchor="w", pady=2)

        # detalle por estación
        tk.Label(body, text="Detalle por estación (estación: total (pref/norm)):", bg="#ffffff", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10,2))
        lines = [f"{r['station']}: {r['total']} ({r['pref']}/{r['normal']})" for r in self.station_records]
        tk.Label(body, text=", ".join(lines), wraplength=680, justify="left", bg="#ffffff").pack(anchor="w")

        ttk.Button(body, text="Cerrar", command=self.root.quit).pack(pady=14)

if __name__ == "__main__":
    root = tk.Tk()
    app = ServitransporteApp(root)
    root.mainloop()
