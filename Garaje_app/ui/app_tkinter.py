import tkinter as tk
from tkinter import ttk, messagebox


class AppTkinter:
    """Interfaz gráfica del sistema de gestión de garaje."""

    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Sistema de Gestión de Garaje")
        self.root.geometry("800x500")
        self.root.configure(bg="#F4F6F7")
        self.root.resizable(False, False)

        self.crear_componentes()

    def crear_componentes(self):
        """Construye todos los elementos visuales de la ventana."""

        # Título principal
        titulo = tk.Label(
            self.root,
            text="Sistema de Gestión de Garaje",
            font=("Arial", 20, "bold"),
            bg="#9C1554",
            fg="white",
            pady=15
        )
        titulo.pack(fill="x")

        # Subtítulo
        subtitulo = tk.Label(
            self.root,
            text="Registro y control de vehículos",
            font=("Arial", 15, "italic"),
            bg="#F4F6F7",
            fg="#C43F6B",
            pady=10
        )
        subtitulo.pack()

        # Frame del formulario
        frame_form = tk.LabelFrame(
            self.root,
            text="Datos del vehículo",
            font=("Arial", 11, "bold"),
            bg="#F4F6F7",
            fg="#1F3A5F",
            padx=15,
            pady=15
        )
        frame_form.pack(fill="x", padx=20, pady=10)

        # Variables
        self.var_placa = tk.StringVar()
        self.var_marca = tk.StringVar()
        self.var_propietario = tk.StringVar()

        # Etiquetas y entradas
        tk.Label(frame_form, text="Placa:", font=("Arial", 10, "bold"), bg="#F4F6F7").grid(row=0, column=0, padx=10, pady=8, sticky="w")
        tk.Entry(frame_form, textvariable=self.var_placa, width=25, font=("Arial", 10)).grid(row=0, column=1, padx=10, pady=8)

        tk.Label(frame_form, text="Marca:", font=("Arial", 10, "bold"), bg="#F4F6F7").grid(row=0, column=2, padx=10, pady=8, sticky="w")
        tk.Entry(frame_form, textvariable=self.var_marca, width=25, font=("Arial", 10)).grid(row=0, column=3, padx=10, pady=8)

        tk.Label(frame_form, text="Propietario:", font=("Arial", 10, "bold"), bg="#F4F6F7").grid(row=1, column=0, padx=10, pady=8, sticky="w")
        tk.Entry(frame_form, textvariable=self.var_propietario, width=25, font=("Arial", 10)).grid(row=1, column=1, padx=10, pady=8)

        # Frame para botones
        frame_botones = tk.Frame(frame_form, bg="#F4F6F7")
        frame_botones.grid(row=1, column=2, columnspan=2, pady=10)

        btn_agregar = tk.Button(
            frame_botones,
            text="Agregar vehículo",
            command=self.agregar_vehiculo,
            bg="#279CA0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=16
        )
        btn_agregar.pack(side="left", padx=10)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar_campos,
            bg="#E47B70",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12
        )
        btn_limpiar.pack(side="left", padx=10)

        # Tabla
        frame_tabla = tk.LabelFrame(
            self.root,
            text="Vehículos registrados",
            font=("Arial", 11, "bold"),
            bg="#F4F6F7",
            fg="#1F3A5F",
            padx=10,
            pady=10
        )
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=10)

        columnas = ("placa", "marca", "propietario")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=10)

        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.column("placa", width=150, anchor="center")
        self.tabla.column("marca", width=180, anchor="center")
        self.tabla.column("propietario", width=220, anchor="center")

        self.tabla.pack(fill="both", expand=True)

        # Etiqueta inferior
        self.lbl_total = tk.Label(
            self.root,
            text="Total de vehículos registrados: 0",
            font=("Arial", 10, "bold"),
            bg="#D5DBDB",
            fg="#1F3A5F",
            pady=8
        )
        self.lbl_total.pack(fill="x", side="bottom")

    def agregar_vehiculo(self):
        """Obtiene los datos del formulario y los registra."""
        placa = self.var_placa.get()
        marca = self.var_marca.get()
        propietario = self.var_propietario.get()

        exito, mensaje = self.servicio.agregar_vehiculo(placa, marca, propietario)

        if exito:
            self.actualizar_tabla()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", mensaje)
        else:
            messagebox.showwarning("Aviso", mensaje)

    def limpiar_campos(self):
        """Limpia las cajas de texto del formulario."""
        self.var_placa.set("")
        self.var_marca.set("")
        self.var_propietario.set("")

    def actualizar_tabla(self):
        """Actualiza la tabla con los vehículos registrados."""
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for vehiculo in self.servicio.listar_vehiculos():
            self.tabla.insert("", "end", values=(vehiculo.placa, vehiculo.marca, vehiculo.propietario))

        self.lbl_total.config(
            text=f"Total de vehículos registrados: {self.servicio.total_vehiculos()}"
        )