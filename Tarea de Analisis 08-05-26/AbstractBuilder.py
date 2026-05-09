class ReporteBuilder:
    def agregar_encabezado(self):
        pass

    def agregar_datos(self):
        pass

    def agregar_resumen(self):
        pass


class ReporteMultasBuilder(ReporteBuilder):
    def __init__(self):
        self.reporte = {}

    def agregar_encabezado(self):
        self.reporte["titulo"] = "Reporte de Multas"

    def agregar_datos(self):
        self.reporte["datos"] = ["Multa 1", "Multa 2"]

    def agregar_resumen(self):
        self.reporte["resumen"] = "Total de multas: 2"

    def obtener_reporte(self):
        return self.reporte


builder = ReporteMultasBuilder()
builder.agregar_encabezado()
builder.agregar_datos()
builder.agregar_resumen()

print(builder.obtener_reporte())