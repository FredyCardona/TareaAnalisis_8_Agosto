
class ReporteMultasPagadas:
    def generar(self):
        return {
            "tipo_reporte": "Multas pagadas",
            "descripcion": "Muestra todas las multas que ya fueron pagadas.",
            "ejemplo_datos": [
                {
                    "placa": "P123ABC",
                    "estado": "pagada",
                    "monto_final": 500.00,
                    "fecha_pago": "2026-05-04"
                }
            ]
        }


class ReporteMultasPendientes:
    def generar(self):
        return {
            "tipo_reporte": "Multas pendientes",
            "descripcion": "Muestra las multas que todavía no han sido pagadas.",
            "ejemplo_datos": [
                {
                    "placa": "P456DEF",
                    "estado": "pendiente",
                    "monto_base": 300.00
                }
            ]
        }


class ReporteMultasPorEstado:
    def generar(self):
        return {
            "tipo_reporte": "Conteo de multas por estado",
            "descripcion": "Cuenta cuántas multas están pagadas y cuántas están pendientes.",
            "ejemplo_datos": {
                "total_pagadas": 5,
                "total_pendientes": 3,
                "total_multas": 8
            }
        }


class ReporteMultasPorPlaca:
    def generar(self):
        return {
            "tipo_reporte": "Consulta de multas por placa",
            "descripcion": "Busca las multas asociadas a una placa específica.",
            "ejemplo_datos": [
                {
                    "placa": "P789GHI",
                    "tipo_infraccion": "Exceso de velocidad",
                    "estado": "pendiente"
                }
            ]
        }


# Factory Method
def crear_reporte(tipo):
    if tipo == "pagadas":
        return ReporteMultasPagadas()
    elif tipo == "pendientes":
        return ReporteMultasPendientes()
    elif tipo == "estado":
        return ReporteMultasPorEstado()
    elif tipo == "placa":
        return ReporteMultasPorPlaca()
    else:
        raise ValueError("Tipo de reporte no válido.")


# Pruebas
print("=== FACTORY METHOD - SISTEMA DE MULTAS ===\n")

reporte1 = crear_reporte("pagadas")
print(reporte1.generar())

print("\n-----------------------------\n")

reporte2 = crear_reporte("pendientes")
print(reporte2.generar())

print("\n-----------------------------\n")

reporte3 = crear_reporte("estado")
print(reporte3.generar())

print("\n-----------------------------\n")

reporte4 = crear_reporte("placa")
print(reporte4.generar())