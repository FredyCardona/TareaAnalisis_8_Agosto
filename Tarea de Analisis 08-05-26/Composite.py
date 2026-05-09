class MenuItem:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self):
        print(self.nombre)


class MenuGrupo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.items = []

    def agregar(self, item):
        self.items.append(item)

    def mostrar(self):
        print(self.nombre)
        for item in self.items:
            item.mostrar()


menu_reportes = MenuGrupo("Reportes")
menu_reportes.agregar(MenuItem("Multas pagadas"))
menu_reportes.agregar(MenuItem("Multas pendientes"))

menu_reportes.mostrar()