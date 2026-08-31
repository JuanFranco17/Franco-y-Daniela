class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def show(self):
        print(f"Data = {self.data}")      
        print(f"Next = {self.next}")


class Linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def insert_first(self, data):
        new_node = Node(data)
        if (self.head == None):
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.size += 1

    def insert_last(self,data):
        new_node = Node(data)
        if (self.head == None):
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1    
    def insert_at(self,data,position):
        if (position == 0):
            self.insert_first(data)
        elif (position == self.size):
            self.insert_last(data)
        elif (position > self.size):
            print("the data can´t be inserted")
        else:
            previous = self.head
            k=0
            while k < position-1:
                previous = previous.next
            new_node = Node(data)
            new_node.next = previous.next
            previous.next = new_node
            self.size += 1


    def delete_at(self, position):
        if position < 0 or position >= self.size:
            print("Posición no válida")
            return


        if position == 0:
            self.head = self.head.next
            if self.size == 1:
                self.tail = None
            self.size -= 1
            return

        current = self.head
        for _ in range(position - 1):
            current = current.next

        current.next = current.next.next
        if position == self.size - 1:
            self.tail = current
        self.size -= 1

    def delete_song(self, titulo):
        current = self.head
        previous = None

        while current:
            if current.data[0] == titulo:

                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

            
                if current == self.tail:
                    self.tail = previous

                self.size -= 1
                print(f"Canción '{titulo}' eliminada.")
                return

            previous = current
            current = current.next

        print(f"La canción '{titulo}' no fue encontrada.")


    def show_list(self):
        # print(f"Head = {self.head} --- Tail = {self.tail} --- Size = {self.size}")
        # print("Nodes: ")
        current = self.head
        while current is not None:
            print("________________________________")
            print(f"Titulo: {current.data[0]}\n Artista: {current.data[1]}\n Año: {current.data[2]}\n Genero: {current.data[3]}")
            return
        current = current.next


new_list = Linked_list()
while True:
    print("\n---mlp titulo (ya lo edite 29 veces)---")
    print("1. Insertar cancion")
    print("2. Buscar cancion")
    print("3. Mostrar canciones")
    print("4. eliminar cancion")
    print("5. fin del programa")
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        print("Insertar cancion")
        titulo = input("Inserte el titulo de la cancion: ")
        artista = input("Inserte el nombre del artista: ")
        anio = input("Inserte el año de la canción: ")
        genero = input("Inserte el genero: ")
        new_list.insert_last([titulo, artista, anio, genero])
    elif opcion == "2":
        print("Buscar cancion")
    elif opcion == "3":
        print("Mostrar canciones")
        new_list.show_list()
    elif opcion == "4": 
        print("VAMOS A ELIMINAR UNA CANCION")
        titulo = input("Inserte el titulo de la cancion a eliminar: ")
        new_list.delete_song(titulo)
    elif opcion == "5":
        print("Programa terminado")
        break
    else:
        print("Opcion no valida")