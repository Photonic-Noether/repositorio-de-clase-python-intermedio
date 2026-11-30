class Estudiante:
    def __init__(self, nombre, curso):
        self.nombre = nombre
        self.curso = curso

    def presentarse(self):
        return f"Hola, soy {self.nombre} y estoy en {self.curso}"


def cuadrados(numeros):
    return [n ** 2 for n in numeros]


if __name__ == "__main__":
    yo = Estudiante("Edwin", "Python Intermedio")
    print(yo.presentarse())
    print("Cuadrados del 1 al 5:", cuadrados(range(1, 6)))