class MultaBuilder:
    def __init__(self):
        self.multa = {}

    def agregar_placa(self, placa):
        self.multa["placa"] = placa
        return self

    def agregar_monto(self, monto):
        self.multa["monto"] = monto
        return self

    def agregar_estado(self, estado):
        self.multa["estado"] = estado
        return self

    def construir(self):
        return self.multa


multa = (
    MultaBuilder()
    .agregar_placa("P123ABC")
    .agregar_monto(500)
    .agregar_estado("pendiente")
    .construir()
)

print(multa)