import tkinter as tk
from tkinter import messagebox, ttk
import numpy_financial as npf

class CalculadoraFinancieraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de VAN y TIR - Alquileres e Inversiones")
        self.root.geometry("520x620")
        self.root.resizable(False, False)

        # Estilo
        style = ttk.Style()
        style.theme_use("clam")

        # Titulo Principal
        title_label = tk.Label(
            root, text="Calculadora de VAN y TIR", font=("Helvetica", 16, "bold")
        )
        title_label.pack(pady=10)

        # Frame de Entradas
        frame_inputs = tk.LabelFrame(root, text=" Datos del Proyecto ", font=("Helvetica", 11, "bold"), padx=15, pady=10)
        frame_inputs.pack(fill="x", padx=20, pady=5)

        # Inversión Inicial
        tk.Label(frame_inputs, text="Inversión Inicial ($):", font=("Helvetica", 10)).grid(row=0, column=0, sticky="w", pady=4)
        self.entry_inversion = tk.Entry(frame_inputs, font=("Helvetica", 10))
        self.entry_inversion.insert(0, "2000000")
        self.entry_inversion.grid(row=0, column=1, pady=4, sticky="e")

        # Plazo Total en Meses
        tk.Label(frame_inputs, text="Plazo Total (Meses):", font=("Helvetica", 10)).grid(row=1, column=0, sticky="w", pady=4)
        self.entry_plazo = tk.Entry(frame_inputs, font=("Helvetica", 10))
        self.entry_plazo.insert(0, "24")
        self.entry_plazo.grid(row=1, column=1, pady=4, sticky="e")

        # Meses de Gracia / Obra
        tk.Label(frame_inputs, text="Meses de Obra / Sin ingreso:", font=("Helvetica", 10)).grid(row=2, column=0, sticky="w", pady=4)
        self.entry_gracia = tk.Entry(frame_inputs, font=("Helvetica", 10))
        self.entry_gracia.insert(0, "3")
        self.entry_gracia.grid(row=2, column=1, pady=4, sticky="e")

        # Alquiler Inicial
        tk.Label(frame_inputs, text="Alquiler Inicial ($):", font=("Helvetica", 10)).grid(row=3, column=0, sticky="w", pady=4)
        self.entry_alquiler = tk.Entry(frame_inputs, font=("Helvetica", 10))
        self.entry_alquiler.insert(0, "500000")
        self.entry_alquiler.grid(row=3, column=1, pady=4, sticky="e")

        # Ajuste Trimestral (%)
        tk.Label(frame_inputs, text="Ajuste Trimestral (%):", font=("Helvetica", 10)).grid(row=4, column=0, sticky="w", pady=4)
        self.entry_ajuste = tk.Entry(frame_inputs, font=("Helvetica", 10))
        self.entry_ajuste.insert(0, "8.5")
        self.entry_ajuste.grid(row=4, column=1, pady=4, sticky="e")

        # TNA de Descuento (%)
        tk.Label(frame_inputs, text="TNA de Referencia / Costo (%):", font=("Helvetica", 10)).grid(row=5, column=0, sticky="w", pady=4)
        self.entry_tna = tk.Entry(frame_inputs, font=("Helvetica", 10))
        self.entry_tna.insert(0, "17.5")
        self.entry_tna.grid(row=5, column=1, pady=4, sticky="e")

        # Botón Calcular
        btn_calcular = tk.Button(
            root, text="Calcular VAN y TIR", font=("Helvetica", 11, "bold"),
            bg="#2e7d32", fg="white", activebackground="#1b5e20", activeforeground="white",
            command=self.calcular
        )
        btn_calcular.pack(pady=15, fill="x", padx=20)

        # Frame de Resultados
        frame_results = tk.LabelFrame(root, text=" Resultados ", font=("Helvetica", 11, "bold"), padx=15, pady=10)
        frame_results.pack(fill="both", expand=True, padx=20, pady=5)

        self.lbl_van = tk.Label(frame_results, text="VAN / VPN: -", font=("Helvetica", 11, "bold"), fg="#1565c0", anchor="w")
        self.lbl_van.pack(fill="x", pady=2)

        self.lbl_tir = tk.Label(frame_results, text="TIR Mensual: -", font=("Helvetica", 11, "bold"), fg="#2e7d32", anchor="w")
        self.lbl_tir.pack(fill="x", pady=2)

        self.lbl_total_cobrado = tk.Label(frame_results, text="Total Cobrado: -", font=("Helvetica", 10), anchor="w")
        self.lbl_total_cobrado.pack(fill="x", pady=2)

        self.lbl_flujo_neto = tk.Label(frame_results, text="Ganancia Neta (Total - Inversión): -", font=("Helvetica", 10), anchor="w")
        self.lbl_flujo_neto.pack(fill="x", pady=2)

        self.lbl_recupero = tk.Label(frame_results, text="Recupero de Inversión: -", font=("Helvetica", 10), anchor="w")
        self.lbl_recupero.pack(fill="x", pady=2)

    def calcular(self):
        try:
            # Lectura de parámetros
            inv_inicial = float(self.entry_inversion.get())
            plazo = int(self.entry_plazo.get())
            gracia = int(self.entry_gracia.get())
            alquiler_inicial = float(self.entry_alquiler.get())
            ajuste_pct = float(self.entry_ajuste.get()) / 100.0
            tna = float(self.entry_tna.get()) / 100.0

            # Tasa mensual de descuento
            tasa_mensual = tna / 12.0

            # Generación de la serie de flujos de caja
            flujos = [-inv_inicial]
            alquiler_actual = alquiler_inicial
            total_cobrado = 0.0
            mes_recupero = None
            acumulado = -inv_inicial

            for m in range(1, plazo + 1):
                if m <= gracia:
                    monto = 0.0
                else:
                    # Ajuste cada 3 meses de cobro efectivo
                    meses_cobrando = m - gracia
                    if meses_cobrando > 1 and (meses_cobrando - 1) % 3 == 0:
                        alquiler_actual *= (1 + ajuste_pct)
                    monto = alquiler_actual

                flujos.append(monto)
                total_cobrado += monto
                acumulado += monto

                if mes_recupero is None and acumulado >= 0:
                    mes_recupero = m

            # Cálculo de VAN y TIR
            van = npf.npv(tasa_mensual, flujos)
            tir_mensual = npf.irr(flujos)

            # Mostrar Resultados
            self.lbl_van.config(text=f"VAN / VPN: ${van:,.2f}".replace(",", "@").replace(".", ",").replace("@", "."))
            self.lbl_tir.config(text=f"TIR Mensual: {tir_mensual * 100:.2f}%")
            self.lbl_total_cobrado.config(text=f"Total Cobrado: ${total_cobrado:,.2f}".replace(",", "@").replace(".", ",").replace("@", "."))
            
            ganancia_neta = total_cobrado - inv_inicial
            self.lbl_flujo_neto.config(text=f"Ganancia Neta (Total - Inversión): ${ganancia_neta:,.2f}".replace(",", "@").replace(".", ",").replace("@", "."))

            if mes_recupero:
                self.lbl_recupero.config(text=f"Recupero de Inversión: Mes {mes_recupero} ({mes_recupero - gracia}° mes de cobro)")
            else:
                self.lbl_recupero.config(text="Recupero de Inversión: No recupera en el plazo ingresado")

        except ValueError:
            messagebox.showerror("Error de Entrada", "Por favor ingresá números válidos en todos los campos.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraFinancieraApp(root)
    root.mainloop()