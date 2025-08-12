#lista de notas de los cortes
corte1 = [1.2, 2.2, 3.5]
corte2 = [1.2, 2.2, 3.5]


def mostrar_menu():
    print("----- Menú -----")
    print("1. agregar una nota al corte1")
    print("2. agregar una nota al corte2")
    print("3. Eliminar un nota del corte1")
    print("4. Eliminar un nota del corte2")
    print("5. Ver notas corte1")
    print("6. Ver notas corte2")
    print("7. Salir")

def agregar_elemento(corte):
    num1 = float(input("Introduce la nota a agregar: "))
    if num1 > 0:
        corte.append(num1)
        print(f"nota '{num1}' agregada.")
    else:
        print("la nota no puede ser un nuemro negativo ")


def eliminar_elemento(corte):
    if len(corte) == 0:
        print("La lista está vacía, no se puede eliminar nada.")
        return
    print("Lista actual:", corte)
    eliminar = input("Introduce el elemento que deseas eliminar: ")
    try:
        elemento = float(eliminar)
        if elemento in corte:
            corte.remove(elemento)
            print(f"Elemento '{elemento}' eliminado.")
        else:
            print(f"Elemento '{elemento}' no encontrado en la lista.")
    except ValueError:
        print("Entrada inválida. Por favor introduce un número.")


def ver_lista(corte):
    if corte:
        print("Lista actual:", corte)
    else:
        print("La lista está vacía.")

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-7): ")

        if opcion == "1":
            agregar_elemento(corte1)
        elif opcion == "2":
            agregar_elemento(corte2)
        elif opcion == "3":
            eliminar_elemento(corte1)
        elif opcion == "4":
            eliminar_elemento(corte2)
        elif opcion == "5":
            ver_lista(corte1)
        elif opcion == "6":
            ver_lista(corte2)
        elif opcion == "7":
            print("¡Adiós!")
            break
        else:
            print("Opción no válida, por favor elige una opción entre 1 y 7.")


if __name__ == "__main__":
    main()