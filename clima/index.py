import tkinter as tk

class PescaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎣 ¿Se puede pescar?")
        self.root.geometry("420x380")
        self.root.configure(bg="#dff6ff")

        self.clima = None
        self.corriente_var = tk.BooleanVar()

        # Enunciado principal
        tk.Label(root, text="¿Se puede pescar?", font=("Arial", 22, "bold"), 
                 bg="#dff6ff", fg="#004080").pack(pady=(15,5))

        # Subtítulo
        tk.Label(root, text="Elige las condiciones:", font=("Arial", 14, "bold"), 
                 bg="#dff6ff").pack(pady=5)

        # Botones de clima
        self.clima_frame = tk.Frame(root, bg="#dff6ff")
        self.clima_frame.pack(pady=10)

        self.botones_clima = {}
        climas = [("☀️ Soleado", "Soleado", "#ffe97f"),
                  ("☁️ Nublado", "Nublado", "#b0c4de"),
                  ("🌧️ Lluvioso", "Lluvioso", "#87cefa")]

        for i, (texto, valor, color) in enumerate(climas):
            btn = tk.Button(self.clima_frame, text=texto, font=("Arial", 12, "bold"), bg=color,
                            command=lambda v=valor, b=color: self.seleccionar_clima(v, b))
            btn.grid(row=0, column=i, padx=10)
            self.botones_clima[valor] = btn

        # Switch corriente
        corriente_frame = tk.Frame(root, bg="#dff6ff")
        corriente_frame.pack(pady=15)
        tk.Checkbutton(corriente_frame, text="🌊 Hay corriente", variable=self.corriente_var,
                       font=("Arial", 12), bg="#dff6ff").pack()

        # Botón verificar
        tk.Button(root, text="Verificar 🎣", font=("Arial", 14, "bold"), bg="#4CAF50", fg="white",
                  command=self.verificar).pack(pady=20)

        # Resultado
        self.resultado_label = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#dff6ff")
        self.resultado_label.pack(pady=10)

    def seleccionar_clima(self, clima, color_base):
        self.clima = clima
        # Resetear colores de todos los botones
        for valor, btn in self.botones_clima.items():
            if valor == "Soleado":
                btn.config(bg="#ffe97f")
            elif valor == "Nublado":
                btn.config(bg="#b0c4de")
            elif valor == "Lluvioso":
                btn.config(bg="#87cefa")
        # Resaltar el seleccionado
        self.botones_clima[clima].config(bg="lightgreen")

    def verificar(self):
        if not self.clima:
            self.resultado_label.config(text="⚠️ Selecciona un clima primero", fg="orange")
            return

        # Mostrar mensaje temporal
        self.resultado_label.config(text="⏳ Calculando...", fg="blue")
        self.root.after(2000, self.mostrar_resultado)  # esperar 2 segundos

    def mostrar_resultado(self):
        corriente = self.corriente_var.get()

        # Reglas
        if self.clima == "Soleado" and corriente:
            resultado, color = "✅ Se puede pescar cerca", "green"
        elif self.clima == "Soleado" and not corriente:
            resultado, color = "✅ Se puede pescar", "green"
        elif self.clima == "Nublado" and corriente:
            resultado, color = "❌ No se puede pescar", "red"
        elif self.clima == "Nublado" and not corriente:
            resultado, color = "✅ Se puede pescar cerca", "green"
        elif self.clima == "Lluvioso" and corriente:
            resultado, color = "❌ No se puede pescar", "red"
        elif self.clima == "Lluvioso" and not corriente:
            resultado, color = "✅ Se puede pescar cerca", "green"
        else:
            resultado, color = "⚠️ Condición no definida", "orange"

        self.resultado_label.config(text=resultado, fg=color)


if __name__ == "__main__":
    root = tk.Tk()
    app = PescaApp(root)
    root.mainloop()
