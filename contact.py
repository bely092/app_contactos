from typing import List, Optional
#import sqlite3  # Se usará cuando se implemente la base de datos

class Contacto:
    """Clase que representa un contacto individual"""
    
    def __init__(self, nombre: str, apellido: str, telefono: str, email: str, id_contacto: int = None):
        """
        Inicializa los atributos de la clase
        Los atributos son las caracteristicas del contacto
        """
        self.id = id_contacto
        self.nombre = nombre
        self.apellido = apellido
        self.telefono = telefono
        self.email = email
    
    def __str__(self):
        """string del contacto"""
        return f"{self.nombre} {self.apellido} - {self.telefono} - {self.email}"
    
    def to_dict(self):
        """Convertir contacto a diccionario para manejarlo"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'apellido': self.apellido,
            'telefono': self.telefono,
            'email': self.email
        }


class GestorContactos:
    """Clase que maneja la logica para los contactos"""
    
    def __init__(self):
        self.contactos = []
        self.siguiente_id = 1
    
    def agregar_contacto(self, nombre: str, apellido: str, telefono: str, email: str) -> bool:
        """Agrega un nuevo contacto"""
        try:
            # Validaciones basicas, raise se usa para mostrar errores y strip para borrar espacios vacíos
            if not nombre.strip() or not apellido.strip():
                raise ValueError("Nombre y apellido son obligatorios")
            
            # Aca se crearia la conexión a la base de datos
            # Aca se verificar si existe el mismo mail, esto se modificaria cuando se implemente la base de datos
            if any(c.email.lower() == email.lower() for c in self.contactos if email):
                raise ValueError("Existe un contacto con este email") 

            # Aca se insertaria en la base de datos, esto tambien se modificaria o se eliminaria
            contacto = Contacto(nombre.strip(), apellido.strip(), telefono.strip(), email.strip(), self.siguiente_id)
            self.contactos.append(contacto)
            self.siguiente_id += 1
            return True
            
            # Aca se deberia cerrar la conexion a la base de datos, antes del except
        except ValueError as e:
            raise e
        except Exception as e:
            raise Exception(f"Error al agregar contacto: {str(e)}")
    
    def eliminar_contacto(self, contacto_id: int) -> bool:
        """Elimina un contacto por ID"""
        try:
            # Aca se deberia abrir la conexion a la base de datos e implementar el delete de la tabla

            # buscar contacto por id es una función que está más abajo, acá se usaría
            # se llama a la funcion buscar_contacto_por_id
            contacto = self.buscar_contacto_por_id(contacto_id)
            if contacto:
                self.contactos.remove(contacto)
                return True
            return False
        # Esto queda para mostrar errores
        except Exception as e:
            raise Exception(f"Error al eliminar contacto: {str(e)}")
    
    def modificar_contacto(self, contacto_id: int, nombre: str, apellido: str, telefono: str, email: str) -> bool:
        """Modifica un contacto existente"""
        try:
            # Validaciones, strip se usa para borrar espacios vacios
            if not nombre.strip() or not apellido.strip():
                raise ValueError("Nombre y apellido son obligatorios")
            # Aca se debería abrir la conexion a la base de datos e implementar el update de la tabla

            # buscar contacto por id es una funcion que esta mas abajo, aca se usaria
            # se llama a la funcion buscar_contacto_por_id
            contacto = self.buscar_contacto_por_id(contacto_id)
            if contacto:
                # Aca se seleccionaria el contacto por id de la base, esto se modificaria
                if any(c.email.lower() == email.lower() and c.id != contacto_id for c in self.contactos if email):
                    raise ValueError("Ya existe otro contacto con este email")
                
                # Aca se haria el update en la base de datos, esto tambien se modificaria
                # se usaria un update con where id = contacto_id
                contacto.nombre = nombre.strip()
                contacto.apellido = apellido.strip()
                contacto.telefono = telefono.strip()
                contacto.email = email.strip()
                return True
            return False
            
        except ValueError as e:
            raise e
        except Exception as e:
            raise Exception(f"Error al modificar contacto: {str(e)}")
    
    def buscar_contacto_por_id(self, contacto_id: int) -> Optional[Contacto]:
        """Busca por ID"""
        # Aca se deberia abrir la conexion a la base de datos e implementar el select de la tabla
        # esta funcion busca por el id y se usaria en eliminar o modificar los contactos
        return next((c for c in self.contactos if c.id == contacto_id), None)
    
    def listar_contactos(self) -> List[Contacto]:
        """Todos los contactos"""
        # Se abre la conexion a la base de datos y se hace un select, esto se modificaria
        return self.contactos.copy()


class DatabaseConfig:
    """Configuracion de base de datos"""
    
    # Aca se define el nombre de la base de datos
    DB_NAME = "contactos.db"
    
    # Los metodos estaticos no necesitan una instancia de la clase para ser usados
    @staticmethod
    def crear_tablas():
        """Crea las tablas necesarias en la base de datos"""
        pass
    
    @staticmethod
    def obtener_conexion():
        """Obtiene la conexion a la base de datos"""
        pass