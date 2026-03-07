# Importamos la clase que contiene toda la lógica del sistema
from biblioteca_app.servicios.biblioteca_servicios import BibliotecaServicio

# Creamos una instancia del servicio de biblioteca
biblioteca = BibliotecaServicio()


# Función que contiene el menú interactivo del sistema
def menu():
    # Bucle infinito para mantener el programa en ejecución
    while True:

        # Menú de opciones que verá el usuario
        print("\n===== SISTEMA BIBLIOTECA =====")
        print("1. Añadir libro")
        print("2. Quitar libro")
        print("3. Registrar usuario")
        print("4. Dar de baja usuario")
        print("5. Prestar libro")
        print("6. Devolver libro")
        print("7. Buscar por título")
        print("8. Buscar por autor")
        print("9. Buscar por categoría")
        print("10. Listar libros de usuario")
        print("11. Salir")

        # Se solicita al usuario seleccionar una opción
        opcion = input("Seleccione una opción: ")

        # ---------------- AÑADIR LIBRO ----------------
        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            isbn = input("ISBN: ")

            biblioteca.añadir_libro(titulo, autor, categoria, isbn)

        # ---------------- QUITAR LIBRO ----------------
        elif opcion == "2":
            isbn = input("ISBN del libro: ")
            biblioteca.quitar_libro(isbn)

        # ---------------- REGISTRAR USUARIO ----------------
        elif opcion == "3":
            nombre = input("Nombre del usuario: ")
            id_usuario = input("ID usuario: ")

            biblioteca.registrar_usuario(nombre, id_usuario)

        # ---------------- DAR DE BAJA USUARIO ----------------
        elif opcion == "4":
            id_usuario = input("ID usuario: ")
            biblioteca.dar_baja_usuario(id_usuario)

        # ---------------- PRESTAR LIBRO ----------------
        elif opcion == "5":
            id_usuario = input("ID usuario: ")
            isbn = input("ISBN libro: ")

            biblioteca.prestar_libro(id_usuario, isbn)

        # ---------------- DEVOLVER LIBRO ----------------
        elif opcion == "6":
            id_usuario = input("ID usuario: ")
            isbn = input("ISBN libro: ")

            biblioteca.devolver_libro(id_usuario, isbn)

        # ---------------- BUSCAR POR TITULO ----------------
        elif opcion == "7":
            titulo = input("Título: ")
            biblioteca.buscar_por_titulo(titulo)

        # ---------------- BUSCAR POR AUTOR ----------------
        elif opcion == "8":
            autor = input("Autor: ")
            biblioteca.buscar_por_autor(autor)

        # ---------------- BUSCAR POR CATEGORIA ----------------
        elif opcion == "9":
            categoria = input("Categoría: ")
            biblioteca.buscar_por_categoria(categoria)

        # ---------------- LISTAR LIBROS DE USUARIO ----------------
        elif opcion == "10":
            id_usuario = input("ID usuario: ")
            biblioteca.listar_libros_usuario(id_usuario)

        # ---------------- SALIR DEL SISTEMA ----------------
        elif opcion == "11":
            print("Saliendo del sistema...")
            break

        # Si el usuario ingresa una opción incorrecta
        else:
            print("Opción inválida")


# Llamamos a la función menú para iniciar el programa
menu()