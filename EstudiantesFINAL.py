# ---------- MENU Principal ----------

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: Debe ingresar una opción entre 1 y 6.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")


# Validacion

def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad):
    return edad > 0


def validar_nota(nota):
    return 1.0 <= nota <= 7.0


# Lista

def agregar_estudiante(lista_estudiantes):
    nombre = input("Ingrese el nombre del estudiante: ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío.")
        return

    try:
        edad = int(input("Ingrese la edad: "))
    except ValueError:
        print("Error: La edad debe ser un número entero.")
        return

    if not validar_edad(edad):
        print("Error: La edad debe ser mayor que cero.")
        return

    try:
        nota = float(input("Ingrese la nota (1.0 - 7.0): "))
    except ValueError:
        print("Error: La nota debe ser un número decimal.")
        return

    if not validar_nota(nota):
        print("Error: La nota debe estar entre 1.0 y 7.0.")
        return

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "aprobado": False
    }

    lista_estudiantes.append(estudiante)
    print("Estudiante agregado correctamente.")


def buscar_estudiante(lista_estudiantes, nombre):
    for posicion in range(len(lista_estudiantes)):
        if lista_estudiantes[posicion]["nombre"] == nombre:
            return posicion

    return -1


def actualizar_estados(lista_estudiantes):
    for estudiante in lista_estudiantes:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False


def mostrar_estudiantes(lista_estudiantes):
    actualizar_estados(lista_estudiantes)

    print("\n=========== LISTA DE ESTUDIANTES ============")

    if len(lista_estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return

    for estudiante in lista_estudiantes:
        estado = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
        print("=" * 45)
        print(f"\nNombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado}")
        print("=" * 45)


# Opciones

estudiantes = []

while True:
    mostrar_menu()
    opcion = leer_opcion()
    # Opcion 1
    if opcion == 1:
        agregar_estudiante(estudiantes)


    # Opcion 2
    elif opcion == 2:
        nombre_buscar = input("Ingrese el nombre del estudiante a buscar: ")

        posicion = buscar_estudiante(estudiantes, nombre_buscar)

        if posicion != -1:
            estudiante = estudiantes[posicion]

            print("\nEstudiante encontrado:")
            print(f"Posición: {posicion}")
            print(f"Nombre: {estudiante['nombre']}")
            print(f"Edad: {estudiante['edad']}")
            print(f"Nota: {estudiante['nota']}")
            print(f"Aprobado: {estudiante['aprobado']}")
        else:
            print("Estudiante no encontrado.")
   
    # Opcion 3
    elif opcion == 3:
        nombre_eliminar = input("Ingrese el nombre del estudiante a eliminar: ")

        posicion = buscar_estudiante(estudiantes, nombre_eliminar)

        if posicion != -1:
            del estudiantes[posicion]
            print("Estudiante eliminado correctamente.")
        else:
            print(f"El estudiante '{nombre_eliminar}' no se encuentra registrado.")
    
    # Opcion 4
    elif opcion == 4:
        actualizar_estados(estudiantes)
        print("Estados actualizados correctamente.")

    # Opcion 5
    elif opcion == 5:
        mostrar_estudiantes(estudiantes)
    # Opcion 6
    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break