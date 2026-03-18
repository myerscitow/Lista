# Clase que representa la lista de tareas
class ToDoList:
    def __init__(self, archivo="tareas.txt"):
        # Nombre del archivo donde se guardan las tareas
        self.archivo = archivo

    def agregar_tarea(self, tarea):
        """
        Agrega una nueva tarea al archivo.
        Se abre el archivo en modo 'a' (append) para no borrar contenido previo.
        """
        with open(self.archivo, "a", encoding="utf-8") as f:
            f.write(tarea + "\n")
        print("Tarea agregada correctamente.")

    def mostrar_tareas(self):
        """
        Muestra todas las tareas almacenadas en el archivo.
        Si el archivo está vacío, informa al usuario.
        """
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                tareas = f.readlines()

            if not tareas:
                print("No hay tareas pendientes.")
                return

            print("\nLista de tareas:")
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea.strip()}")

        except FileNotFoundError:
            print("No existe el archivo de tareas.")

    def completar_tarea(self, numero):
        """
        Elimina una tarea del archivo según su número.
        Este método simula completar una tarea eliminándola.
        """
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                tareas = f.readlines()

            if numero < 1 or numero > len(tareas):
                print("Número de tarea inválido.")
                return

            # Eliminamos la tarea seleccionada
            tarea_eliminada = tareas.pop(numero - 1)

            # Reescribimos el archivo sin la tarea eliminada
            with open(self.archivo, "w", encoding="utf-8") as f:
                f.writelines(tareas)

            print(f"Tarea completada y eliminada: {tarea_eliminada.strip()}")

        except FileNotFoundError:
            print("No existe el archivo de tareas.")


# Menú interactivo
def menu():
    lista = ToDoList()

    while True:
        print("\n--- MENU TO-DO LIST ---")
        print("1. Agregar tarea")
        print("2. Mostrar tareas")
        print("3. Completar tarea")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            tarea = input("Ingrese la tarea: ")
            lista.agregar_tarea(tarea)

        elif opcion == "2":
            lista.mostrar_tareas()

        elif opcion == "3":
            lista.mostrar_tareas()
            try:
                num = int(input("Número de tarea a completar: "))
                lista.completar_tarea(num)
            except ValueError:
                print("Debe ingresar un número válido.")

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida.")


# Punto de entrada del programa
if __name__ == "__main__":
    menu()