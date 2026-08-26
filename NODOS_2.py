class Cancion: 
    def __init__(self, titulo, artista, ano, genero): 
        self.titulo = titulo
        self.artista = artista
        self.ano = ano
        self.genero = genero
        self.next = None

class Linked_list: 
    def __init__(self): 
        self.head = None
        self.tail = None
        self.size = 0 

    def insert(self, titulo, artista, ano, genero):
        cancion_nueva = Cancion(titulo, artista, ano, genero)
        if self.head is None:         
            self.head = cancion_nueva
            self.tail = cancion_nueva
        else:
            self.tail.next = cancion_nueva   
            self.tail = cancion_nueva            
        self.size += 1

    def show_list(self):
        print(f"Head: {self.head} Tail: {self.tail} Size: {self.size}")
        print("Canciones: ")
        current = self.head
        while current is not None: 
            siguiente_titulo = current.next.titulo if current.next else "None"
            print(f"Título: {current.titulo} Artista: {current.artista} Año: {current.ano} Género: {current.genero} Siguiente: {siguiente_titulo}")
            current = current.next

    def buscar(self, termino):
        actual = self.head
        while actual is not None:
            if termino == actual.titulo or termino == actual.artista or termino == actual.genero:
                print("Pillelo:", actual.titulo, actual.artista, actual.ano, actual.genero)
            actual = actual.next

Lista_Cancion = Linked_list()

Lista_Cancion.insert("Tararea", "AlcolirykoZ", "2017", "Hip Hop")
Lista_Cancion.insert("Do I Wanna Know?", "Arctic Monkeys", "2013", "Indie Rock")
Lista_Cancion.insert("Medallo", "Blessd", "2021", "Regueton")
Lista_Cancion.insert("La Torre de Babel", "Los Tres", "1997", "Rock en Español")
Lista_Cancion.insert("505", "Arctic Monkeys", "2007", "Indie Rock")
Lista_Cancion.insert("El Despilfarro", "AlcolirykoZ", "2020", "Hip Hop")
Lista_Cancion.insert("Las Morras", "Blessd", "2023", "Regueton")
Lista_Cancion.insert("Fluorescent Adolescent", "Arctic Monkeys", "2007", "Indie Rock")
Lista_Cancion.insert("Aranjuez", "AlcolirykoZ", "2021", "Hip Hop")
Lista_Cancion.insert("Quien TV", "Blessd", "2022", "Regueton")
Lista_Cancion.show_list


while True:
    print("_______________________________________________")
    
    print("MENÚ DE CANCIONES")
    print("1. insertar cancion:")
    print("2. Buscar canción (por título, artista o género)")
    print("3. Mostrar toda la lista")
    print("4. Salir")
    opcion = input("seleccione una opcion")

    if opcion =="1": 
        print("insertar cancion")
        titulo = input("inserte el titulo de la cancion:")
        artista = input("inserte el nombre del artista ")
        ano = input("inserte el ano de la cancion:")
        genero = input("inserte el genero de la cancion:")
        Lista:Cancion.insert_last([titulo, ])

    elif opcion == "2":
        print("Buscar cancion")
    elif opcion =="3":
        print("Mostrar Canciones")
    elif opcion == "4":
        print("programa terminado")
        break
    else:
        print("Opcion no valida")