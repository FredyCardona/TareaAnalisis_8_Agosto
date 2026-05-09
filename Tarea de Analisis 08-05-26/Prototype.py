import copy

multa_base = {
    "descripcion": "Exceso de velocidad",
    "monto_base": 500,
    "estado": "pendiente"
}

nueva_multa = copy.deepcopy(multa_base)
nueva_multa["placa"] = "P456DEF"

print(nueva_multa)