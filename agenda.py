class Contacto:

    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo


class AgendaTelefonica:

    def __init__(self):
        self.contactos = []

    def registrar(self):

        print("\n=== REGISTRAR CONTACTO ===")

        nombre = input("Ingrese el nombre: ")
        telefono = input("Ingrese el teléfono: ")
        correo = input("Ingrese el correo: ")

        contacto = Contacto(nombre, telefono, correo)
        self.contactos.append(contacto)

        print("\nContacto registrado correctamente.")

    def buscar(self):

        nombre = input("\nIngrese el nombre a buscar: ")

        encontrado = False

        for contacto in self.contactos:

            if contacto.nombre.lower() == nombre.lower():

                print("\n====== CONTACTO ENCONTRADO ======")
                print("Nombre:", contacto.nombre)
                print("Teléfono:", contacto.telefono)
                print("Correo:", contacto.correo)

                encontrado = True

        if not encontrado:

            print("\nContacto no encontrado.")

    def mostrar(self):

        print("\n====== CONTACTOS ======")

        if len(self.contactos) == 0:

            print("No existen contactos registrados.")
            return

        for contacto in self.contactos:

            print("----------------------------")
            print("Nombre:", contacto.nombre)
            print("Teléfono:", contacto.telefono)
            print("Correo:", contacto.correo)

    def eliminar(self):

        nombre = input("\nIngrese el nombre del contacto: ")

        for contacto in self.contactos:

            if contacto.nombre.lower() == nombre.lower():

                self.contactos.remove(contacto)

                print("\nContacto eliminado correctamente.")
                return

        print("\nContacto no encontrado.")


agenda = AgendaTelefonica()

while True:

    print("\n==============================")
    print("      AGENDA TELEFÓNICA")
    print("==============================")
    print("1. Registrar contacto")
    print("2. Buscar contacto")
    print("3. Mostrar contactos")
    print("4. Eliminar contacto")
    print("5. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":

        agenda.registrar()

    elif opcion == "2":

        agenda.buscar()

    elif opcion == "3":

        agenda.mostrar()

    elif opcion == "4":

        agenda.eliminar()

    elif opcion == "5":

        print("\nPrograma finalizado.")
        break

    else:

        print("\nOpción incorrecta.")