# Diagrama de clases UML

```mermaid
classDiagram
    class Cliente {
        +nombre
        +email
        +telefono
        +direccion
        +validar_datos()
        +tipo_cliente()
        +beneficio()
        +__str__()
        +__eq__(otro)
    }

    class ClienteRegular {
        +tipo_cliente()
        +beneficio()
    }

    class ClientePremium {
        +tipo_cliente()
        +beneficio()
    }

    class ClienteCorporativo {
        +tipo_cliente()
        +beneficio()
    }

    Cliente <|-- ClienteRegular
    Cliente <|-- ClientePremium
    Cliente <|-- ClienteCorporativo
```
