class Cancion: 
    def __init__(self, data): 
        self.data = data  
        self.next = None

class Linked_list: 
    def __init__(self): 
        self.head = None
        self.tail = None
        self.size = 0 

    def insert(self, data):
        cancion_nueva = Cancion(data)
        if self.head is None:         
            self.head = cancion_nueva
            self.tail = cancion_nueva
        else:
            self.tail.next = cancion_nueva   
            self.tail = cancion_nueva            
        self.size += 1

    def show_list(self):
        if self.head is None:
            print("La lista esta vacia.")
            return

        current = self.head
        while current is not None: 
            print(f"Titulo: {current.data[0]} artista: {current.data[1]} año: {current.data[2]} genero: {current.data[3]}")
            current = current.next

    def serch_song(self, busqueda, categoria):
        current = self.head
        while current is not None:
            if current.data[categoria-1].lower() == busqueda.lower():
                print("La canción encontrada es: ")
                print(f"Titulo: {current.data[0]} artista: {current.data[1]} año: {current.data[2]} genero: {current.data[3]}")
                return
    
            print("No se encontro coincidencias")
            break





Lista_Cancion = Linked_list()

while True:
    print("\n Nuevo Menú")
    print("1. Insertar canción")
    print("2. Buscar canción")
    print("3. Mostrar canciones")
    print("4. Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        print("\n[Insertar canción]")
        titulo = input("Inserte el título: ")
        artista = input("Inserte el artista: ")
        anio = input("Inserte el año: ")
        genero = input("Inserte el género: ")
        
        datos_cancion = [titulo, artista, anio, genero]
        Lista_Cancion.insert(datos_cancion)
        print("Cancion agregada")

    elif opcion == "2":
        print("\nBuscar cancion")
        print("Ingrese la categoria en la que va a buscar \n1. Titulo de la canion \n2. Artista \n3. Año de lanzamiento \n4. Genero de la canción")
        categoria = int(input( "\nCategoria: "))
        buscar = input("Buscar: ")
        Lista_Cancion.serch_song(buscar, categoria)
        
    elif opcion == "3":
        print("\nLista de canciones")
        Lista_Cancion.show_list()

    elif opcion == "4":
        print("Programa terminado")
        break

    else:
        print("Opción no valida")