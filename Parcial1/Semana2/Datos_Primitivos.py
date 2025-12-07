import math


# primero se crea una clase para calcular los datos d eun circulo
class Circulo:

    # Requiere el ID (el cual sera int) y el radio ( se usara un float).
    def __init__(self, id_circulo, radio):
        # Tipo de dato primitivo int para el identificador único.
        self._id = id_circulo
        # Tipo de dato primitivo float para el radio.
        self._radio = 0.0
        # Usamos la propiedad para la validación inicial
        self.radio = radio

    # @property se usa para acceder al id
    @property
    def id(self):
        return self._id

    # @property para acceder al radio
    @property
    def radio(self):
        return self._radio

    # a continuacion se logra modificar los datos del radio
    @radio.setter
    def radio(self, valor):
        if valor <= 0:
            # Manejo de errores para datos incorrectos
            raise ValueError("El radio debe ser un valor positivo.")
        self._radio = valor

    # CalcularArea es una función o metodo que devuelve un valor float,
    # se utiliza para calcular el área de un círculo (pi * radio^2).
    def calcular_area(self):
        # math.pi es una constante de tipo float.
        # ** 2 es el operador de potencia .
        return math.pi * (self._radio ** 2)

    # CalcularPerimetro es una función o metodo que devuelve un valor float,
    # se utiliza para calcular el perímetro de un círculo (2 * pi * radio).
    def calcular_perimetro(self):
        return 2 * math.pi * self._radio


# -------------------------------------------------------------------

# --- Clase Rectangulo ---
class Rectangulo:

    # Requiere el ancho y el alto (float).
    def __init__(self, ancho, alto):
        # Tipo de dato primitivo float para las dimensiones.
        self._ancho = 0.0
        self._alto = 0.0
        # Tipo de dato primitivo bool (booleano) para verificar si es un cuadrado.
        self._es_cuadrado = False

        # Usamos los setters de las propiedades para la validar
        self.ancho = ancho
        self.alto = alto
        # La propiedad 'es_cuadrado' se actualiza automáticamente con los setters

    # Propiedad para acceder al ancho (tipo float)
    @property
    def ancho(self):
        return self._ancho

    # Propiedad para modificar y validar el ancho
    @ancho.setter
    def ancho(self, valor):
        if valor <= 0:
            raise ValueError("El ancho debe ser un valor positivo.")
        self._ancho = valor
        self._actualizar_es_cuadrado()  # Llama al método para actualizar el booleano

    # Propiedad para acceder al alto (tipo float)
    @property
    def alto(self):
        return self._alto

    # Propiedad para modificar y validar el alto
    @alto.setter
    def alto(self, valor):
        if valor <= 0:
            raise ValueError("El alto debe ser un valor positivo.")
        self._alto = valor
        self._actualizar_es_cuadrado()  # Llama al método para actualizar el booleano

    # Propiedad de solo lectura que devuelve el estado (tipo boolean).
    @property
    def es_cuadrado(self):
        return self._es_cuadrado

    # Metodo "privado" (convención con _) para actualizar el estado booleano
    # Este metodo utiliza tipos float y asigna un tipo boolean.
    def _actualizar_es_cuadrado(self):
        # Compara los valores float y asigna el resultado (True/False)
        self._es_cuadrado = (self._ancho == self._alto)

    # CalcularArea es una función o metodo que devuelve un valor float (área = ancho * alto).
    def calcular_area(self):
        return self._ancho * self._alto

    # CalcularPerimetro es una función o metodo que devuelve un valor float (Perímetro = 2 * (ancho + alto)).
    def calcular_perimetro(self):
        return 2 * (self._ancho + self._alto)


# -------------------------------------------------------------------
# --- Bloque Principal para probar las figuras ---
if __name__ == "__main__":
    print("Ejemplo de Círculo (float, int)")

    # Creación de un círculo con ID (int) = 202 y Radio (float) = 4.5
    mi_circulo = Circulo(202, 4.5)

    print(f"ID del Círculo (int): {mi_circulo.id}")
    print(f"Radio (float): {mi_circulo.radio:.2f}")
    # Llamamos a los métodos
    print(f"Área: {mi_circulo.calcular_area():.2f}")

    print("\n--- Ejemplo de Rectángulo (float, bool) ---")

    # Creación de un rectángulo que SÍ es un cuadrado
    mi_cuadrado = Rectangulo(6.0, 6.0)

    print(f"Ancho (float): {mi_cuadrado.ancho:.2f}")
    print(f"Alto (float): {mi_cuadrado.alto:.2f}")
    print(f"Perímetro: {mi_cuadrado.calcular_perimetro():.2f}")

    # Se utiliza el valor booleano (bool)
    print(f"¿Es un cuadrado? (bool): {mi_cuadrado.es_cuadrado}")

    # Ejemplo de un rectángulo que NO es cuadrado
    mi_rect = Rectangulo(15.5, 8.0)
    print(f"\nAncho (Rect): {mi_rect.ancho:.2f}, Alto (Rect): {mi_rect.alto:.2f}")
    print(f"¿Es un cuadrado? (bool): {mi_rect.es_cuadrado}")