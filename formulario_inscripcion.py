"""
Formulario de inscripcion de estudiantes
Tkinter + .grid()

Widgets requeridos:
  - Checkbutton  -> intereses / servicios adicionales
  - Combobox     -> carrera
  - Listbox      -> materias disponibles (seleccion multiple) y lista de inscritos
  - Messagebox   -> validaciones, confirmaciones y errores
  - Radiobutton  -> modalidad de estudio (una sola opcion)
"""

import tkinter as tk
from tkinter import ttk, messagebox


class FormularioInscripcion(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Inscripción de Estudiantes")
        self.resizable(False, False)
        self.configure(padx=15, pady=15)

        # Variables de control
        self.var_nombre = tk.StringVar()
        self.var_matricula = tk.StringVar()
        self.var_carrera = tk.StringVar()
        self.var_modalidad = tk.StringVar(value="Presencial")
        self.var_beca = tk.BooleanVar()
        self.var_transporte = tk.BooleanVar()
        self.var_boletin = tk.BooleanVar()

        self.estudiantes = []  # lista de diccionarios con los inscritos

        self.crear_widgets()

    # ------------------------------------------------------------------
    # Construccion de la interfaz (todo con .grid())
    # ------------------------------------------------------------------
    def crear_widgets(self):
        # Titulo
        ttk.Label(
            self, text="Formulario de Inscripción",
            font=("Segoe UI", 16, "bold"),
        ).grid(row=0, column=0, columnspan=4, pady=(0, 12))

        # --- Datos personales -------------------------------------------
        marco_datos = ttk.LabelFrame(self, text="Datos del estudiante")
        marco_datos.grid(row=1, column=0, columnspan=2, sticky="nsew",
                         padx=(0, 8), pady=5)

        ttk.Label(marco_datos, text="Nombre completo:").grid(
            row=0, column=0, sticky="w", padx=8, pady=6)
        ttk.Entry(marco_datos, textvariable=self.var_nombre, width=28).grid(
            row=0, column=1, padx=8, pady=6)

        ttk.Label(marco_datos, text="Matrícula:").grid(
            row=1, column=0, sticky="w", padx=8, pady=6)
        ttk.Entry(marco_datos, textvariable=self.var_matricula, width=28).grid(
            row=1, column=1, padx=8, pady=6)

        # Combobox: carrera
        ttk.Label(marco_datos, text="Carrera:").grid(
            row=2, column=0, sticky="w", padx=8, pady=6)
        self.combo_carrera = ttk.Combobox(
            marco_datos, textvariable=self.var_carrera, state="readonly",
            width=25,
            values=["Ingeniería de Software", "Ingeniería Civil",
                    "Administración de Empresas", "Contabilidad",
                    "Psicología", "Derecho"],
        )
        self.combo_carrera.grid(row=2, column=1, padx=8, pady=6)
        self.combo_carrera.bind("<<ComboboxSelected>>", self.al_elegir_carrera)

        # --- Radiobutton: modalidad -------------------------------------
        marco_modalidad = ttk.LabelFrame(self, text="Modalidad de estudio")
        marco_modalidad.grid(row=1, column=2, sticky="nsew", padx=8, pady=5)

        for i, modalidad in enumerate(["Presencial", "Semipresencial", "Virtual"]):
            ttk.Radiobutton(
                marco_modalidad, text=modalidad, value=modalidad,
                variable=self.var_modalidad, command=self.al_elegir_modalidad,
            ).grid(row=i, column=0, sticky="w", padx=12, pady=5)

        # --- Checkbutton: servicios adicionales -------------------------
        marco_extras = ttk.LabelFrame(self, text="Servicios adicionales")
        marco_extras.grid(row=1, column=3, sticky="nsew", padx=(8, 0), pady=5)

        ttk.Checkbutton(marco_extras, text="Solicitar beca",
                        variable=self.var_beca).grid(
            row=0, column=0, sticky="w", padx=12, pady=5)
        ttk.Checkbutton(marco_extras, text="Transporte universitario",
                        variable=self.var_transporte).grid(
            row=1, column=0, sticky="w", padx=12, pady=5)
        ttk.Checkbutton(marco_extras, text="Recibir boletín por correo",
                        variable=self.var_boletin).grid(
            row=2, column=0, sticky="w", padx=12, pady=5)

        # --- Listbox: materias disponibles (seleccion multiple) ---------
        marco_materias = ttk.LabelFrame(self, text="Materias (Ctrl para varias)")
        marco_materias.grid(row=2, column=0, columnspan=2, sticky="nsew",
                            padx=(0, 8), pady=5)

        self.lista_materias = tk.Listbox(
            marco_materias, selectmode=tk.EXTENDED, height=7,
            exportselection=False, width=34,
        )
        self.lista_materias.grid(row=0, column=0, padx=(8, 0), pady=8)
        for materia in ["Programación I", "Matemática Discreta", "Física General",
                        "Inglés Técnico", "Base de Datos", "Redes",
                        "Estadística", "Ética Profesional"]:
            self.lista_materias.insert(tk.END, materia)

        scroll1 = ttk.Scrollbar(marco_materias, orient="vertical",
                                command=self.lista_materias.yview)
        scroll1.grid(row=0, column=1, sticky="ns", pady=8, padx=(0, 8))
        self.lista_materias.configure(yscrollcommand=scroll1.set)

        # --- Listbox: estudiantes inscritos -----------------------------
        marco_inscritos = ttk.LabelFrame(self, text="Estudiantes inscritos")
        marco_inscritos.grid(row=2, column=2, columnspan=2, sticky="nsew",
                             padx=(8, 0), pady=5)

        self.lista_inscritos = tk.Listbox(marco_inscritos, height=7, width=36,
                                          exportselection=False)
        self.lista_inscritos.grid(row=0, column=0, padx=(8, 0), pady=8)
        self.lista_inscritos.bind("<Double-Button-1>", self.ver_detalle)

        scroll2 = ttk.Scrollbar(marco_inscritos, orient="vertical",
                                command=self.lista_inscritos.yview)
        scroll2.grid(row=0, column=1, sticky="ns", pady=8, padx=(0, 8))
        self.lista_inscritos.configure(yscrollcommand=scroll2.set)

        ttk.Label(marco_inscritos, text="(doble clic para ver detalle)",
                  font=("Segoe UI", 8)).grid(row=1, column=0, columnspan=2,
                                             pady=(0, 6))

        # --- Botones ----------------------------------------------------
        ttk.Button(self, text="Inscribir", command=self.inscribir).grid(
            row=3, column=0, sticky="ew", padx=(0, 4), pady=(10, 0))
        ttk.Button(self, text="Limpiar", command=self.limpiar).grid(
            row=3, column=1, sticky="ew", padx=4, pady=(10, 0))
        ttk.Button(self, text="Eliminar seleccionado",
                   command=self.eliminar).grid(
            row=3, column=2, sticky="ew", padx=4, pady=(10, 0))
        ttk.Button(self, text="Salir", command=self.salir).grid(
            row=3, column=3, sticky="ew", padx=(4, 0), pady=(10, 0))

    # ------------------------------------------------------------------
    # Eventos
    # ------------------------------------------------------------------
    def al_elegir_carrera(self, _evento=None):
        messagebox.showinfo("Carrera seleccionada",
                            f"Seleccionaste: {self.var_carrera.get()}")

    def al_elegir_modalidad(self):
        if self.var_modalidad.get() == "Virtual":
            messagebox.showinfo(
                "Modalidad virtual",
                "Recuerda que la modalidad virtual requiere conexión estable "
                "a internet.")

    def inscribir(self):
        nombre = self.var_nombre.get().strip()
        matricula = self.var_matricula.get().strip()
        carrera = self.var_carrera.get()
        indices = self.lista_materias.curselection()
        materias = [self.lista_materias.get(i) for i in indices]

        # Validaciones con messagebox
        if not nombre or not matricula:
            messagebox.showwarning("Campos incompletos",
                                   "Debes escribir el nombre y la matrícula.")
            return
        if not matricula.isdigit():
            messagebox.showerror("Matrícula inválida",
                                 "La matrícula debe contener solo números.")
            return
        if any(e["matricula"] == matricula for e in self.estudiantes):
            messagebox.showerror("Duplicado",
                                 "Ya existe un estudiante con esa matrícula.")
            return
        if not carrera:
            messagebox.showwarning("Carrera", "Selecciona una carrera.")
            return
        if not materias:
            messagebox.showwarning("Materias",
                                   "Selecciona al menos una materia.")
            return

        extras = []
        if self.var_beca.get():
            extras.append("Beca")
        if self.var_transporte.get():
            extras.append("Transporte")
        if self.var_boletin.get():
            extras.append("Boletín")

        datos = {
            "nombre": nombre, "matricula": matricula, "carrera": carrera,
            "modalidad": self.var_modalidad.get(), "materias": materias,
            "extras": extras,
        }

        resumen = (f"Nombre: {nombre}\nMatrícula: {matricula}\n"
                   f"Carrera: {carrera}\nModalidad: {datos['modalidad']}\n"
                   f"Materias: {', '.join(materias)}\n"
                   f"Servicios: {', '.join(extras) if extras else 'Ninguno'}")

        if messagebox.askyesno("Confirmar inscripción",
                               f"¿Deseas inscribir al estudiante?\n\n{resumen}"):
            self.estudiantes.append(datos)
            self.lista_inscritos.insert(tk.END, f"{matricula} - {nombre}")
            messagebox.showinfo("Éxito", "Estudiante inscrito correctamente.")
            self.limpiar(confirmar=False)

    def ver_detalle(self, _evento=None):
        sel = self.lista_inscritos.curselection()
        if not sel:
            return
        e = self.estudiantes[sel[0]]
        messagebox.showinfo(
            "Detalle del estudiante",
            f"Nombre: {e['nombre']}\nMatrícula: {e['matricula']}\n"
            f"Carrera: {e['carrera']}\nModalidad: {e['modalidad']}\n"
            f"Materias: {', '.join(e['materias'])}\n"
            f"Servicios: {', '.join(e['extras']) if e['extras'] else 'Ninguno'}")

    def eliminar(self):
        sel = self.lista_inscritos.curselection()
        if not sel:
            messagebox.showwarning("Eliminar",
                                   "Selecciona un estudiante de la lista.")
            return
        if messagebox.askokcancel("Eliminar", "¿Eliminar al estudiante seleccionado?"):
            self.lista_inscritos.delete(sel[0])
            del self.estudiantes[sel[0]]
            messagebox.showinfo("Eliminado", "Registro eliminado.")

    def limpiar(self, confirmar=True):
        if confirmar and not messagebox.askyesno(
                "Limpiar", "¿Deseas borrar los datos del formulario?"):
            return
        self.var_nombre.set("")
        self.var_matricula.set("")
        self.var_carrera.set("")
        self.var_modalidad.set("Presencial")
        self.var_beca.set(False)
        self.var_transporte.set(False)
        self.var_boletin.set(False)
        self.lista_materias.selection_clear(0, tk.END)

    def salir(self):
        if messagebox.askyesno("Salir", "¿Seguro que deseas salir?"):
            self.destroy()


if __name__ == "__main__":
    FormularioInscripcion().mainloop()
