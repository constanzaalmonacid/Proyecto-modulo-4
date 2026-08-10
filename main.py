import tkinter as tk
from tkinter import ttk, messagebox

from clientes import ClienteRegular, ClientePremium, ClienteCorporativo


clientes = []
indice_seleccionado = None


def crear_cliente():
    nombre = entrada_nombre.get()
    email = entrada_email.get()
    telefono = entrada_telefono.get()
    direccion = entrada_direccion.get()
    tipo = combo_tipo.get()

    if nombre.strip() == "":
        raise ValueError("Debe ingresar un nombre.")

    if tipo == "Regular":
        return ClienteRegular(nombre, email, telefono, direccion)
    elif tipo == "Premium":
        return ClientePremium(nombre, email, telefono, direccion)
    else:
        return ClienteCorporativo(nombre, email, telefono, direccion)


def agregar_cliente():
    try:
        cliente = crear_cliente()

        # __eq__ permite saber si ya existe un cliente con el mismo email.
        if cliente in clientes:
            messagebox.showwarning("Aviso", "Ya existe un cliente con ese email.")
            return

        clientes.append(cliente)
        actualizar_tabla()
        limpiar_campos()
        messagebox.showinfo("Guardado", f"Cliente agregado:\n{cliente}")

    except ValueError as error:
        messagebox.showerror("Error", str(error))


def editar_cliente():
    global indice_seleccionado

    if indice_seleccionado is None:
        messagebox.showwarning("Aviso", "Primero selecciona un cliente.")
        return

    try:
        cliente_nuevo = crear_cliente()

        # Evita repetir el email de otro cliente.
        for i, cliente in enumerate(clientes):
            if i != indice_seleccionado and cliente_nuevo == cliente:
                messagebox.showwarning("Aviso", "Ya existe otro cliente con ese email.")
                return

        clientes[indice_seleccionado] = cliente_nuevo
        actualizar_tabla()
        limpiar_campos()
        messagebox.showinfo("Editado", "Cliente editado correctamente.")

    except ValueError as error:
        messagebox.showerror("Error", str(error))


def eliminar_cliente():
    global indice_seleccionado

    if indice_seleccionado is None:
        messagebox.showwarning("Aviso", "Primero selecciona un cliente.")
        return

    respuesta = messagebox.askyesno("Eliminar", "¿Deseas eliminar este cliente?")

    if respuesta:
        clientes.pop(indice_seleccionado)
        actualizar_tabla()
        limpiar_campos()


def limpiar_campos():
    global indice_seleccionado

    entrada_nombre.delete(0, tk.END)
    entrada_email.delete(0, tk.END)
    entrada_telefono.delete(0, tk.END)
    entrada_direccion.delete(0, tk.END)
    combo_tipo.set("Regular")
    indice_seleccionado = None

    for item in tabla.selection():
        tabla.selection_remove(item)


def actualizar_tabla():
    for item in tabla.get_children():
        tabla.delete(item)

    # Aquí se usa polimorfismo: cada subclase responde distinto
    # a tipo_cliente() y beneficio().
    for i, cliente in enumerate(clientes):
        tabla.insert(
            "",
            tk.END,
            values=(
                i + 1,
                cliente.nombre,
                cliente.email,
                cliente.telefono,
                cliente.direccion,
                cliente.tipo_cliente(),
                cliente.beneficio(),
            ),
        )


def seleccionar_cliente(evento):
    global indice_seleccionado

    seleccion = tabla.selection()

    if seleccion:
        datos = tabla.item(seleccion[0], "values")
        indice_seleccionado = int(datos[0]) - 1
        cliente = clientes[indice_seleccionado]

        entrada_nombre.delete(0, tk.END)
        entrada_nombre.insert(0, cliente.nombre)

        entrada_email.delete(0, tk.END)
        entrada_email.insert(0, cliente.email)

        entrada_telefono.delete(0, tk.END)
        entrada_telefono.insert(0, cliente.telefono)

        entrada_direccion.delete(0, tk.END)
        entrada_direccion.insert(0, cliente.direccion)

        combo_tipo.set(cliente.tipo_cliente())


# ---------------- VENTANA PRINCIPAL ----------------
ventana = tk.Tk()
ventana.title("Gestor de Clientes SolutionTech")
ventana.geometry("1050x610")
ventana.configure(bg="#acd8fa")

fuente = ("Segoe UI", 10)
fuente_titulo = ("Segoe UI", 22, "bold")

# Título
titulo = tk.Label(
    ventana,
    text="Gestor de Clientes SolutionTech",
    font=fuente_titulo,
    bg="#405385",
    fg="#6e7bde",
)
titulo.pack(pady=(18, 4))

subtitulo = tk.Label(
    ventana,
    text="Registro de clientes ",
    font=("Segoe UI", 10),
    bg="#fff4f8",
    fg="#405385",
)
subtitulo.pack(pady=(0, 15))

contenedor = tk.Frame(ventana, bg="#d2d2d2")
contenedor.pack(fill="both", expand=True, padx=20, pady=5)

# ---------------- FORMULARIO ----------------
formulario = tk.Frame(contenedor, bg="#75a9c9", padx=18, pady=15)
formulario.pack(side="left", fill="y", padx=(0, 15))


def crear_entrada(texto, fila):
    etiqueta = tk.Label(
        formulario,
        text=texto,
        font=fuente,
        bg="#abcacd",
        fg="#5477b3",
    )
    etiqueta.grid(row=fila * 2, column=0, sticky="w", pady=(7, 3))

    entrada = tk.Entry(
        formulario,
        width=30,
        font=fuente,
        relief="flat",
        bg="white",
    )
    entrada.grid(row=fila * 2 + 1, column=0, ipady=6)
    return entrada


entrada_nombre = crear_entrada("Nombre", 0)
entrada_email = crear_entrada("Email", 1)
entrada_telefono = crear_entrada("Teléfono", 2)
entrada_direccion = crear_entrada("Dirección", 3)

etiqueta_tipo = tk.Label(
    formulario,
    text="Tipo de cliente",
    font=fuente,
    bg="#e0f5ff",
    fg="#657db3",
)
etiqueta_tipo.grid(row=8, column=0, sticky="w", pady=(7, 3))

combo_tipo = ttk.Combobox(
    formulario,
    values=["Regular", "Premium", "Corporativo"],
    state="readonly",
    width=28,
    font=fuente,
)
combo_tipo.grid(row=9, column=0, ipady=3)
combo_tipo.set("Regular")

# Botones
botones = tk.Frame(formulario, bg="#c8d9f1")
botones.grid(row=10, column=0, pady=20)


def boton(texto, comando, fila, columna):
    tk.Button(
        botones,
        text=texto,
        command=comando,
        width=12,
        font=("Segoe UI", 9, "bold"),
        bg="#5bc9d8",
        fg="white",
        activebackground="#47bdb3",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        pady=6,
    ).grid(row=fila, column=columna, padx=4, pady=4)


boton("Agregar", agregar_cliente, 0, 0)
boton("Editar", editar_cliente, 0, 1)
boton("Eliminar", eliminar_cliente, 1, 0)
boton("Limpiar", limpiar_campos, 1, 1)

# ---------------- TABLA ----------------
marco_tabla = tk.Frame(contenedor, bg="#918fcb")
marco_tabla.pack(side="right", fill="both", expand=True)

columnas = ("numero", "nombre", "email", "telefono", "direccion", "tipo", "beneficio")
tabla = ttk.Treeview(marco_tabla, columns=columnas, show="headings")

encabezados = {
    "numero": "N°",
    "nombre": "Nombre",
    "email": "Email",
    "telefono": "Teléfono",
    "direccion": "Dirección",
    "tipo": "Tipo",
    "beneficio": "Beneficio",
}

anchos = {
    "numero": 40,
    "nombre": 120,
    "email": 155,
    "telefono": 100,
    "direccion": 145,
    "tipo": 90,
    "beneficio": 135,
}

for columna in columnas:
    tabla.heading(columna, text=encabezados[columna])
    tabla.column(columna, width=anchos[columna], anchor="center")

estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Treeview", font=fuente, rowheight=28, background="white")
estilo.configure(
    "Treeview.Heading",
    font=("Segoe UI", 9, "bold"),
    background="#5785b4",
    foreground="#095967",
)

barra = ttk.Scrollbar(marco_tabla, orient="vertical", command=tabla.yview)
tabla.configure(yscrollcommand=barra.set)

tabla.pack(side="left", fill="both", expand=True)
barra.pack(side="right", fill="y")

tabla.bind("<<TreeviewSelect>>", seleccionar_cliente)

ventana.mainloop()
