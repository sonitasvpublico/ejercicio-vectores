# Ejercicio: clase Vector (suma, resta, comparar, length)
# Correr:
#   cd ~/Desktop/python-ejercicios/vectores
#   python3 01-vector.py
#import math no es necesario en este caso pero si tenemos funciones de matematicas ya hechas entonces si

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # 1. comparar si son iguales (==)
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # 2. comparar si son diferentes (!=)
    def __ne__(self, other):
        return not self == other

    # 3. sumar vectores (+)
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # 4. restar vectores (-)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    # 5. cambiar signo (-v)
    def __neg__(self):
        return Vector(-self.x, -self.y)

    # 6. multiplicar vector * número
    def __mul__(self, n):
        return Vector(self.x * n, self.y * n)

    # 6b. multiplicar número * vector
    def __rmul__(self, n):
        return Vector(self.x * n, self.y * n)

    # 7. longitud del vector (propiedad .length)
    @property
    def length(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __repr__(self):
        return f'Vector({self.x}, {self.y})'


# Crear objetos
v1 = Vector(2, 3)
v2 = Vector(3, 2)

print(v1 == v2)     # False
print(v1 != v2)     # True
print(v1 + v2)      # Vector(5, 5)
print(v2 + v1)      # Vector(5, 5)
print(v1 - v2)      # Vector(-1, 1)
print(v2 - v1)      # Vector(1, -1)
print(-v1)          # Vector(-2, -3)
print(-v2)          # Vector(-3, -2)
print(v1.length)    # 3.605551275463989
print(v2.length)    # 3.605551275463989
print(v1 * 3)       # Vector(6, 9)
print(3 * v1)       # Vector(6, 9)

v3 = Vector(3, 2)
print(v3 * 5.5)     # Vector(16.5, 11.0)
print(5.5 * v3)     # Vector(16.5, 11.0)
