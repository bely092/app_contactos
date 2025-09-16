from tkinter import messagebox
from interface import InterfazContactos

def main():
    """Funcion principal de la app"""
    try:
        app = InterfazContactos()
        app.ejecutar()
    except Exception as e:
        messagebox.showerror("Error Fatal", f"Error al iniciar: {str(e)}")

if __name__ == "__main__":
    main()
