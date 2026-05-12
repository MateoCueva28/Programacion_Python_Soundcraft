import pyodbc
import json


#  Clase principal: encapsula la conexion y las operaciones
#  CRUD sobre la tabla Catalogo.Artista de Soundcraft

class GestorArtistas:

    # Constructor: lee config.json y establece la conexion

    def __init__(self):
        try:
            # Abrir y cargar los parametros de conexion desde el archivo JSON
            with open('config.json', 'r') as archivo_config:
                config = json.load(archivo_config)

            name_server      = config['name_server']
            database         = config['database']
            username         = config['username']
            password         = config['password']
            controlador_odbc = config['controlador_odbc']

            # Armar la cadena de conexion con los parametros del JSON
            self.connection_string = (
                f"DRIVER={{{controlador_odbc}}};"
                f"SERVER={name_server};"
                f"DATABASE={database};"
                f"UID={username};"
                f"PWD={password}"
            )

            # Establecer la conexion con SQL Server
            self.conexion = pyodbc.connect(self.connection_string)
            print("\n\t Conexion exitosa a SQL Server - Base de datos:", database)

        except FileNotFoundError:
            print("\n\t Error: no se encontro el archivo config.json.")
            raise
        except KeyError as e:
            print(f"\n\t Error: falta el parametro {e} en config.json.")
            raise
        except pyodbc.Error as e:
            print("\n\t Error al conectar a SQL Server:\n", e)
            raise

    # CREATE - Inserta un artista llamando al SP correspondiente
    def insertar_artista(self):
        try:
            print("\n\t\tINSERTAR NUEVO ARTISTA:\n")
            l_id           = int(input("\tIngrese ID del Artista: " ))
            l_nombre       = input("\tIngrese Nombre Artistico:")
            l_pais         = input("\tIngrese Pais de Origen: ")
            l_fecha        = input("\tIngrese Fecha de Registro (YYYY-MM-DD HH:MM:SS): ")
            l_estado       = input("\tIngrese Estado (Activo/Inactivo):  ")
            l_discografia  = int(input("\tIngrese ID de Discografia: "))

            cursor = self.conexion.cursor()
            # Invocar el Store Procedure de insercion
            cursor.execute(
                "EXEC usp_InsertarArtista ?, ?, ?, ?, ?, ?",
                (l_id, l_nombre, l_pais, l_fecha, l_estado, l_discografia)
            )
            cursor.commit()
            print("\n\t Insercion exitosa.\n")

        except ValueError:
            print("\n\t Error: el ID y el ID de Discografia deben ser numeros enteros.")
        except pyodbc.IntegrityError:
            print("\n\t Error: ya existe un artista con ese ID o el ID de Discografia no existe.")
        except pyodbc.Error as e:
            print("\n\t Error de base de datos al insertar:\n", e)

    # READ - Consulta todos los artistas usando el SP de consulta y muestra los resultados 

    def consultar_artistas(self):
        try:
            print("\n\t\tCONSULTA DE ARTISTAS:\n")
            cursor = self.conexion.cursor()
            # Invocar el Store Procedure de consulta
            cursor.execute("EXEC usp_ConsultarArtistas")
            registros = cursor.fetchall()

            if not registros:
                print("\t(No hay artistas registrados.)")
                return

            # Encabezado de tabla
            print(f"\t{'ID':<6} {'Nombre Artistico':<25} {'Pais':<20} {'Fecha Registro':<22} {'Estado':<12} {'ID Discografia'}")
            print("\t" + "-" * 95)
            for r in registros:
                fecha = str(r.fechaRegistroArtista)[:19]
                print(f"\t{r.idArtista:<6} {r.nombreArtisticoArtista:<25} {r.paisOrigenArtista:<20} {fecha:<22} {r.estadoArtista:<12} {r.Discografia_idDiscografia}")

        except pyodbc.Error as e:
            print("\n\t Error de base de datos al consultar:\n", e)

    # UPDATE - Actualiza pais de origen y estado de un artista usando el SP de actualizacion
    def actualizar_artista(self):
        try:
            print("\n\t\tACTUALIZAR ARTISTA:\n")
            l_id     = int(input("\tIngrese ID del Artista a actualizar:        "))
            l_pais   = input("\tIngrese nuevo Pais de Origen:               ")
            l_estado = input("\tIngrese nuevo Estado (Activo/Inactivo):     ")

            cursor = self.conexion.cursor()
            # Invocar el Store Procedure de actualizacion
            cursor.execute(
                "EXEC usp_ActualizarArtista ?, ?, ?",
                (l_id, l_pais, l_estado)
            )
            cursor.commit()
            print("\n\t Actualizacion exitosa.\n")

        except ValueError:
            print("\n\t Error: el ID debe ser un numero entero.")
        except pyodbc.Error as e:
            print("\n\t Error de base de datos al actualizar:\n", e)

    # DELETE - Elimina un artista por ID usando el SP de eliminacion
    def eliminar_artista(self):
        try:
            print("\n\t\tELIMINAR ARTISTA:\n")
            l_id = int(input("\tIngrese ID del Artista a eliminar: "))

            # Confirmacion antes de eliminar
            confirmacion = input(f"\tSeguro que desea eliminar al artista con ID {l_id}? (s/n): ")
            if confirmacion.lower() != 's':
                print("\n\tOperacion cancelada.")
                return

            cursor = self.conexion.cursor()
            # Invocar el Store Procedure de eliminacion
            cursor.execute("EXEC usp_EliminarArtista ?", (l_id,))
            cursor.commit()
            print("\n\t Eliminacion exitosa.\n")

        except ValueError:
            print("\n\t Error: el ID debe ser un numero entero.")
        except pyodbc.Error as e:
            print("\n\t Error de base de datos al eliminar:\n", e)

    # Menu interactivo CRUD
    def ejecutar_menu(self):
        while True:
            print("\n\t************************************")
            print("\t**   SISTEMA CRUD - SOUNDCRAFT    **")
            print("\t**      Gestion de Artistas       **")
            print("\t************************************")
            print("\tOpciones:")
            print("\t  1. Crear / Insertar artista")
            print("\t  2. Consultar artistas")
            print("\t  3. Actualizar artista")
            print("\t  4. Eliminar artista")
            print("\t  5. Salir\n")

            opcion = input("\tSeleccione una opcion (1-5): ")

            if opcion == '1':
                self.insertar_artista()
            elif opcion == '2':
                self.consultar_artistas()
            elif opcion == '3':
                self.actualizar_artista()
            elif opcion == '4':
                self.eliminar_artista()
            elif opcion == '5':
                print("\n\tSaliendo del sistema...\n")
                break
            else:
                print("\n\tOpcion no valida. Ingrese un numero entre 1 y 5.")

    # Cerrar conexion al terminar
    def cerrar_conexion(self):
        try:
            self.conexion.close()
            print("\tConexion cerrada correctamente.\n")
        except pyodbc.Error as e:
            print("\n\tError al cerrar la conexion:\n", e)


#  Programa principal
if __name__ == "__main__":
    gestor = None
    try:
        # Instanciar la clase (la conexion se establece en __init__)
        gestor = GestorArtistas()
        # Ejecutar el menu interactivo
        gestor.ejecutar_menu()

    except Exception:
        print("\n\tEl programa termino debido a un error de conexion.")

    finally:
        # Cerrar la conexion siempre, si llego a abrirse
        if gestor is not None:
            gestor.cerrar_conexion()
