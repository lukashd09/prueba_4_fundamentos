#lista

estudiantes = []

#funciones

def agregar_estudiante():
    nombre = input("Ingrese nombre del estudiante: ")
    edad = int(input("Ingrese edad del estudiante: "))
    nota = float(input("Ingrese la nota del estudiante: "))
    if nota >= 4.0:
        aprobado = True
    else:
        aprobado = False
    estudiante = {
        "nombre":nombre,
        "edad":edad,
        "nota":nota,
        "aprobado": aprobado
    }
    estudiantes.append(estudiante)

def buscar_estudiante():
    buscador_estudiante = input("Ingrese nombre del estudiante que busca: ")
    for estudiante in estudiantes:
        if buscador_estudiante == estudiante["nombre"]:
            print (f"Estudiante encontrado, nombre: {estudiante['nombre']}, edad: {estudiante['edad']}, y su nota {estudiante['nota']}")



def eliminar_estudiante():
    eliminar_a = input("Ingrese el estudiante que desea eliminar: ")
    for estudiante in estudiantes:
        if eliminar_a == estudiante:
            estudiantes.remove(estudiante)
            print("Estudiante eliminado")

def actualizar_datos():
    estudiante_cambiar = input("Ingrese nombre del estudiante que desea cambiar la nota: ")
    for estudiante in estudiantes:
        if estudiante_cambiar == estudiante["nombre"]:
            nueva_nota = float(input("Estudiante encontrado, ingrese nueva nota del estudiante: "))
            estudiante["nota"] = nueva_nota
            if nueva_nota >= 4.0:
                estudiante["aprobado"] = True
            else:
                estudiante["aprobado"] = False
            print("Nota actualizada")


def mostrar_estudiantes():
    print("=== LISTA DE ESTUDIANTES ===")
    for estudiante in estudiantes:
        print(f"Nombre: {estudiante["nombre"]}")
        print(f"Edad: {estudiante["edad"]}")
        print(f"Nota: {estudiante["nota"]}")
        print(f"Estado de aprobacion: {estudiante["aprobado"]}")
        print("********************************************")





def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")


def programa():
    while True: 
        menu()
        opcion = input("Ingrese la opción que desea: ")
        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            buscar_estudiante()
        elif opcion == "3":
            eliminar_estudiante()
        elif opcion == "4":
            actualizar_datos()
        elif opcion == "5":
            mostrar_estudiantes()
        elif opcion == "6":
            print ("Gracias por usar el sistema. Vuelva Pronto")
            break




#programa
programa()
    

    