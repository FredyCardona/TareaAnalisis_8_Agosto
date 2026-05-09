class Configuracion:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(Configuracion, cls).__new__(cls)
            cls._instancia.api_url = "http://127.0.0.1:8000"
        return cls._instancia


config1 = Configuracion()
config2 = Configuracion()

print(config1 is config2)
print(config1.api_url)