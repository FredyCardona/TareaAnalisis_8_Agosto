class ServicioCorreoExterno:
    def enviar_email(self, destino, contenido):
        return f"Correo enviado a {destino}: {contenido}"


class AdaptadorNotificacion:
    def __init__(self, servicio_correo):
        self.servicio_correo = servicio_correo

    def notificar(self, usuario, mensaje):
        return self.servicio_correo.enviar_email(usuario, mensaje)


correo = ServicioCorreoExterno()
notificador = AdaptadorNotificacion(correo)

print(notificador.notificar("usuario@mail.com", "Su cuenta fue bloqueada"))