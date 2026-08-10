class Cliente:
    def __init__(self, nombre, email, telefono, direccion):
        self.nombre = nombre.strip()
        self.email = email.strip().lower()
        self.telefono = telefono.strip()
        self.direccion = direccion.strip()

        self.validar_datos()

    def validar_datos(self):
        # Validar email
        if "@" not in self.email or "." not in self.email:
            raise ValueError("El email no es válido.")

        # Validar teléfono
        telefono_limpio = self.telefono.replace("+", "").replace(" ", "").replace("-", "")
        if not telefono_limpio.isdigit() or len(telefono_limpio) < 8:
            raise ValueError("El teléfono debe contener al menos 8 números.")

        # Validar dirección
        if len(self.direccion) < 5:
            raise ValueError("La dirección debe tener al menos 5 caracteres.")

    def tipo_cliente(self):
        return "Cliente"

    def beneficio(self):
        return "Sin beneficio especial"

    def __str__(self):
        return f"{self.nombre} - {self.email} - {self.tipo_cliente()}"

    def __eq__(self, otro):
        if isinstance(otro, Cliente):
            return self.email == otro.email
        return False


class ClienteRegular(Cliente):
    def tipo_cliente(self):
        return "Regular"

    def beneficio(self):
        return "Atención normal"


class ClientePremium(Cliente):
    def tipo_cliente(self):
        return "Premium"

    def beneficio(self):
        return "10% de descuento"


class ClienteCorporativo(Cliente):
    def tipo_cliente(self):
        return "Corporativo"

    def beneficio(self):
        return "Atención preferencial"
