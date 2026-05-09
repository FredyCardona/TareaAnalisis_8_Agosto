class CanalCorreo:
    def enviar(self, mensaje):
        return f"Enviando por correo: {mensaje}"


class CanalSMS:
    def enviar(self, mensaje):
        return f"Enviando por SMS: {mensaje}"


class Notificacion:
    def __init__(self, canal):
        self.canal = canal

    def enviar_notificacion(self, mensaje):
        return self.canal.enviar(mensaje)


notificacion = Notificacion(CanalCorreo())
print(notificacion.enviar_notificacion("Cuenta bloqueada"))