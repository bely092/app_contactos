import tkinter as tk
from tkinter import ttk, messagebox
from contact import GestorContactos


class InterfazContactos:
    """Interfaz grafica de la app"""
    
    def __init__(self):
        self.gestor = GestorContactos()
        self.root = tk.Tk()
        self.configurar_ventana_principal()
        self.crear_widgets()
        self.actualizar_lista()
    
    def configurar_ventana_principal(self):
        """Configura la ventana principal"""
        self.root.title("APP Gestor de Contactos - ABM")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Configurar para que más o menos sea responsive
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
    
    def crear_widgets(self):
        """Configuracion de interfaz"""
        # el frame es para organizar
        frame_botones = ttk.Frame(self.root)
        frame_botones.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        
        # Botones del abm
        ttk.Button(frame_botones, text="➕ Agregar", command=self.agregar_contacto, width=12).grid(row=0, column=0, padx=5)
        ttk.Button(frame_botones, text="Modificar", command=self.modificar_contacto, width=12).grid(row=0, column=1, padx=5)
        ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_contacto, width=12).grid(row=0, column=2, padx=5)
        ttk.Button(frame_botones, text="Listar", command=self.actualizar_lista, width=12).grid(row=0, column=3, padx=5)
        
        # Frame para la lista de contactos
        frame_lista = ttk.Frame(self.root)
        frame_lista.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)
        frame_lista.grid_rowconfigure(0, weight=1)
        frame_lista.grid_columnconfigure(0, weight=1)
        
        # Treeview es para mostrar contactos, treeview es como una tabla en excel
        columnas = ("ID", "Nombre", "Apellido", "Teléfono", "Email")
        self.tree = ttk.Treeview(frame_lista, columns=columnas, show="headings", selectmode="extended")
        
        # Configurar columnas
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Apellido", text="Apellido")
        self.tree.heading("Teléfono", text="Telefono")
        self.tree.heading("Email", text="Email")
        
        # Configurar ancho de columnas
        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Nombre", width=150, anchor="w")
        self.tree.column("Apellido", width=150, anchor="w")
        self.tree.column("Teléfono", width=120, anchor="center")
        self.tree.column("Email", width=200, anchor="w")
        
        # Scrollbars para poder moverse
        scrollbar_v = ttk.Scrollbar(frame_lista, orient="vertical", command=self.tree.yview)
        scrollbar_h = ttk.Scrollbar(frame_lista, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=scrollbar_v.set, xscrollcommand=scrollbar_h.set)
        
        # Posicionar 
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_v.grid(row=0, column=1, sticky="ns")
        scrollbar_h.grid(row=1, column=0, sticky="ew")

        # Esto es para tener doble clic para modificar
        self.tree.bind("<Double-1>", lambda e: self.modificar_contacto())
        
    def agregar_contacto(self):
        """Muestra para agregar un nuevo contacto"""
        dialog = ContactoDialog(self.root, "Agregar Contacto")
        if dialog.resultado:
            try:
                datos = dialog.resultado
                self.gestor.agregar_contacto(datos['nombre'], datos['apellido'], datos['telefono'], datos['email'])
                self.actualizar_lista()
                messagebox.showinfo("Todo OK", "Contacto agregado correctamente")
            except Exception as e:
                messagebox.showerror("Error", str(e))
    
    def modificar_contacto(self):
        """Muestra ventanita para modificar el contacto seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un contacto para modificar")
            return
        
        item = self.tree.item(seleccion[0])
        contacto_id = int(item['values'][0])
        contacto = self.gestor.buscar_contacto_por_id(contacto_id)
        
        if contacto:
            dialog = ContactoDialog(self.root, "Editar Contacto", contacto)
            if dialog.resultado:
                try:
                    datos = dialog.resultado
                    self.gestor.modificar_contacto(contacto_id, datos['nombre'], datos['apellido'], datos['telefono'], datos['email'])
                    self.actualizar_lista()
                    messagebox.showinfo("OK", "Contacto modificado correctamente")
                except Exception as e:
                    messagebox.showerror("Error", str(e))
    
    def eliminar_contacto(self):
        """Elimina el contacto seleccionado"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un contacto para eliminar")
            return
        
        # Confirmar eliminar, askyesno devuelve True o False es una ventana de confirmación
        respuesta = messagebox.askyesno("Confirmar", "Seguro de que desea eliminar?")
        if respuesta:
            try:
                contactos_eliminados = 0
                for item_id in seleccion:
                    item = self.tree.item(item_id)
                    contacto_id = int(item['values'][0])
                    if self.gestor.eliminar_contacto(contacto_id):
                        contactos_eliminados += 1
                
                self.actualizar_lista()
                messagebox.showinfo("Eliminado", f"{contactos_eliminados} eliminado(s) correctamente")
            except Exception as e:
                messagebox.showerror("Error", str(e))
    
    def actualizar_lista(self):
        """Lista todos los contactos"""
        contactos = self.gestor.listar_contactos()
        self.mostrar_contactos(contactos)
    
    def mostrar_contactos(self, contactos):
        """Muestra la lista de contactos"""
        # Limpiar lista actual, get_children obtiene todos los elementos de la lista
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar contactos
        for contacto in contactos:
            self.tree.insert("", "end", values=(
                contacto.id,
                contacto.nombre,
                contacto.apellido,
                contacto.telefono,
                contacto.email
            ))
    
    def ejecutar(self):
        """Inicia la aplicacion"""
        self.root.mainloop()


class ContactoDialog:
    """Dialogo para agregar/modificar contactos"""
    
    def __init__(self, parent, titulo, contacto=None):
        self.resultado = None
        self.contacto = contacto
        
        # Crear ventana modal
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(titulo)
        self.dialog.geometry("400x300")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Centrar la ventana
        self.centrar_ventana()
        
        self.crear_widgets()

        # Cargar datos
        if self.contacto:
            self.cargar_datos()
        
        # Foco en el primer campo
        self.entry_nombre.focus()
        
        # Esperar a que se cierre el dialogo
        self.dialog.wait_window()
    
    def centrar_ventana(self):
        """Centra la ventana en la pantalla"""
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (300 // 2)
        self.dialog.geometry(f"400x300+{x}+{y}")
    
    def crear_widgets(self):
        """Crea los widgets del dialogo"""
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.pack(fill="both", expand=True)
        
        # Campos del formulario
        ttk.Label(main_frame, text="Nombre:").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_nombre = ttk.Entry(main_frame, width=30, font=("Arial", 10))
        self.entry_nombre.grid(row=0, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(main_frame, text="Apellido:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_apellido = ttk.Entry(main_frame, width=30, font=("Arial", 10))
        self.entry_apellido.grid(row=1, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(main_frame, text="Telefono:").grid(row=2, column=0, sticky="w", pady=5)
        self.entry_telefono = ttk.Entry(main_frame, width=30, font=("Arial", 10))
        self.entry_telefono.grid(row=2, column=1, pady=5, padx=(10, 0))
        
        ttk.Label(main_frame, text="Email:").grid(row=3, column=0, sticky="w", pady=5)
        self.entry_email = ttk.Entry(main_frame, width=30, font=("Arial", 10))
        self.entry_email.grid(row=3, column=1, pady=5, padx=(10, 0))
        
        # Botones
        frame_botones = ttk.Frame(main_frame)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=20)
        
        ttk.Button(frame_botones, text="Guardar", command=self.guardar).pack(side="left", padx=5)
        ttk.Button(frame_botones, text="Cancelar", command=self.cancelar).pack(side="left", padx=5)
        
        # esto sirve para que al presionar Enter se guarden los datos o escape para cancelar
        self.dialog.bind('<Return>', lambda e: self.guardar())
        self.dialog.bind('<Escape>', lambda e: self.cancelar())
    
    def cargar_datos(self):
        """Carga los datos del contacto en el formulario"""
        self.entry_nombre.insert(0, self.contacto.nombre)
        self.entry_apellido.insert(0, self.contacto.apellido)
        self.entry_telefono.insert(0, self.contacto.telefono)
        self.entry_email.insert(0, self.contacto.email)
    
    def guardar(self):
        """Valida y guarda los datos"""
        nombre = self.entry_nombre.get().strip()
        apellido = self.entry_apellido.get().strip()
        telefono = self.entry_telefono.get().strip()
        email = self.entry_email.get().strip()
        
        # Validaciones
        if not nombre:
            messagebox.showerror("Error", "El nombre es obligatorio")
            self.entry_nombre.focus()
            return
        
        if not apellido:
            messagebox.showerror("Error", "El apellido es obligatorio")
            self.entry_apellido.focus()
            return

        if not telefono:
            messagebox.showerror("Error", "El telefono es obligatorio")
            self.entry_telefono.focus()
            return

        # Validación mail
        if email and '@' not in email:
            messagebox.showerror("Error", "El formato del mail no es válido")
            self.entry_email.focus()
            return
        
        self.resultado = {
            'nombre': nombre,
            'apellido': apellido,
            'telefono': telefono,
            'email': email
        }
        
        self.dialog.destroy()
    
    def cancelar(self):
        """Cancela el dialogo"""
        self.dialog.destroy()