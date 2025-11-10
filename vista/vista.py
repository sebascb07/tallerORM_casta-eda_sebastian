from controlador import operaciones

def mostrar_menu() -> None:
    while True:
        print("\n- -- GESTOR DE LIBROS( ORM ) ---")
        print("1. agregar categoria")
        print("2. Agregar libro")
        print("3. Listar todos")
        print("4. Buscar por autor")
        print("5. Actualizar precio por título")
        print("6. Eliminar por título")
        print("7. buscar por categoria")
        print("8. Salir ")
    
        op = input (" Seleccione una opción: ")
        if op == "1":
            nombre_categoria = input("nombre de la nueva categoria: ")
            operaciones.agregar_categoria(nombre_categoria)
        elif op == "2":
            t = input("Título: ")
            a = input("Autor: ")
            p = float(input("Precio: "))
            c = input("categoria: ")
            cat = operaciones.obtener_categoria(c)
            operaciones.agregar(t, a, p, cat.id)
        elif op == "3":
            libros = operaciones.listar()
            if libros:
                print ("\n ID | Tí tulo | Autor | Precio ")
                print (" -------------------------------")
                for x in libros:
                    print(f"{x.id : <2} {x. titulo : <15} {x. autor : <12} {x.precio:>6.2f}")
            else :
                print ("No hay registros.")
        elif op == "4":
            a = input("Autor: ")
            libros = operaciones.buscar_por_autor(a)
            for x in libros:
                print(x)
        elif op == "5":
            t = input("Título: ")
            np = float(input("Nuevo precio: "))
            actualizado = operaciones.actualizar_precio(t , np)
            print (" Actualizado ." if actualizado else "No se encontró el título.")
        elif op == "6":
            t = input("Título a eliminar: ")
            n = operaciones.eliminar_por_titulo(t)
            print (f" Registros eliminados : {n}")
        elif op == "7":
            categoria = input("nombre de la categoria a buscar: ")
            libros = operaciones.buscar_categoria(categoria)
            for l in libros:
                print(l.id, l.titulo,l.autor, l.precio)
        elif op == "8":
            print("Fin de la sesión.")
            break
        else :
            print(" Opción no válida.")

if __name__ == "__main__":
    mostrar_menu()