import sys
sys.stdout.reconfigure(encoding='utf-8')

import pyodbc
import json
import os

class GestorDiscograficas:
    def __init__(self):
        """
        Inicializa la conexión a la base de datos leyendo los parámetros desde config.json
        """
        try:
            ruta_config = os.path.join(os.path.dirname(__file__), 'config.json')
            with open(ruta_config, 'r') as archivo_config:
                config = json.load(archivo_config)
            
            name_server = config['name_server']
            database = config['database']
            driver = config['driver']
            
            # Se utiliza Autenticación de Windows (Trusted_Connection=yes)
            self.connection_string = f'DRIVER={{{driver}}};SERVER={name_server};DATABASE={database};Trusted_Connection=yes;'
            self.conexion = pyodbc.connect(self.connection_string)
            print("✅ Conexión exitosa a la base de datos SoundWave.")
        except Exception as e:
            print(f"❌ Error al conectar a la base de datos: {e}")
            self.conexion = None

    def crear_registro(self):
        print("\n--- CREAR NUEVA DISCOGRÁFICA ---")
        nombre = input("Ingrese el nombre de la discográfica: ")
        pais = input("Ingrese el país: ")
        fecha = input("Ingrese la fecha de fundación (YYYY-MM-DD): ")
        
        try:
            cursor = self.conexion.cursor()
            # Invocación del Store Procedure
            cursor.execute("{CALL SP_InsertarDiscografica (?, ?, ?)}", (nombre, pais, fecha))
            self.conexion.commit()
            print("✅ Registro creado exitosamente.")
        except Exception as e:
            print(f"❌ Error al crear registro: {e}")

    def consultar_registros(self):
        print("\n--- LISTA DE DISCOGRÁFICAS ---")
        try:
            cursor = self.conexion.cursor()
            # Invocación del Store Procedure
            cursor.execute("{CALL SP_ConsultarDiscograficas}")
            filas = cursor.fetchall()
            
            if not filas:
                print("No hay registros en la tabla.")
                return
            
            print(f"{'ID':<5} | {'Nombre':<30} | {'País':<20} | {'Fecha Fundación'}")
            print("-" * 80)
            for fila in filas:
                # Manejo de la fecha dependiendo si el driver lo devuelve como string o date
                if fila.fechaFundacion:
                    fecha_str = fila.fechaFundacion.strftime('%Y-%m-%d') if hasattr(fila.fechaFundacion, 'strftime') else str(fila.fechaFundacion)
                else:
                    fecha_str = 'N/A'
                
                print(f"{fila.discograficaId:<5} | {fila.nombre:<30} | {fila.pais:<20} | {fecha_str}")
        except Exception as e:
            print(f"❌ Error al consultar registros: {e}")

    def actualizar_registro(self):
        print("\n--- ACTUALIZAR DISCOGRÁFICA ---")
        try:
            nombre_actual = input("Ingrese el nombre actual de la discográfica a actualizar: ")
            nombre_nuevo = input("Ingrese el nuevo nombre (o deje vacío para mantener el mismo): ")
            if not nombre_nuevo.strip():
                nombre_nuevo = nombre_actual
            pais = input("Ingrese el nuevo país: ")
            fecha = input("Ingrese la nueva fecha de fundación (YYYY-MM-DD): ")
            
            cursor = self.conexion.cursor()
            # Invocación del Store Procedure
            cursor.execute("{CALL SP_ActualizarDiscografica (?, ?, ?, ?)}", (nombre_actual, nombre_nuevo, pais, fecha))
            self.conexion.commit()
            print("✅ Registro actualizado exitosamente.")
        except Exception as e:
            print(f"❌ Error al actualizar registro: {e}")

    def eliminar_registro(self):
        print("\n--- ELIMINAR DISCOGRÁFICA ---")
        try:
            nombre_discografica = input("Ingrese el nombre exacto de la discográfica a eliminar: ")
            
            cursor = self.conexion.cursor()
            # Invocación del Store Procedure
            cursor.execute("{CALL SP_EliminarDiscografica (?)}", (nombre_discografica,))
            self.conexion.commit()
            print("✅ Registro eliminado exitosamente.")
        except Exception as e:
            print(f"❌ Error al eliminar registro (Puede deberse a integridad referencial si hay artistas asociados): {e}")

    def ejecutar_menu(self):
        """
        Muestra el menú interactivo para ejecutar las operaciones CRUD.
        """
        if not self.conexion:
            print("No se puede iniciar el menú sin una conexión válida a la BD.")
            return

        while True:
            print("\n\t** SISTEMA CRUD OOP SOUNDWAVE (Tabla: Discografica) **")
            print("\t1. Crear registro (CREATE)")
            print("\t2. Consultar registros (READ)")
            print("\t3. Actualizar registro (UPDATE)")
            print("\t4. Eliminar registro (DELETE)")
            print("\t5. Salir")
            
            opcion = input("\nSeleccione una opción (1-5): ")
            
            if opcion == '1':
                self.crear_registro()
            elif opcion == '2':
                self.consultar_registros()
            elif opcion == '3':
                self.actualizar_registro()
            elif opcion == '4':
                self.eliminar_registro()
            elif opcion == '5':
                if self.conexion:
                    self.conexion.close()
                print("🔌 Conexión cerrada. Saliendo del sistema...")
                break
            else:
                print("❌ Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    gestor = GestorDiscograficas()
    gestor.ejecutar_menu()
