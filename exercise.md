**Implement a Vector class**

Implement a `Vector` class with two attributes: `x` and `y`. An object can be instantiated using `Vector(x, y)`, where `x` and `y` are the object's attributes.

You must implement the following dunder methods and properties for the `Vector` class:

1. `__eq__` (equality): 
   `Vector(x1, y1) == Vector(x2, y2)` returns `True` if `x1 == x2` and `y1 == y2`.

2. `__ne__` (inequality): 
   `Vector(x1, y1) != Vector(x2, y2)` returns `True` if `x1 != x2` or `y1 != y2`.

3. `__add__` (addition): 
   `Vector(x1, y1) + Vector(x2, y2)` returns a `Vector(x1 + x2, y1 + y2)` object.

4. `__sub__` (subtraction): 
   `Vector(x1, y1) - Vector(x2, y2)` returns a `Vector(x1 - x2, y1 - y2)` object.

5. `__neg__` (negation): 
   `-Vector(x, y)` returns a `Vector(-x, -y)` object.

6. Implement the necessary dunder methods so that both `Vector(x, y) * n` and `n * Vector(x, y)` return `Vector(x*n, y*n)`. Here, `n` can be either an `int` or a `float`.

7. `length` property: Returns the length of the vector, calculated using `sqrt(x² + y²)`. The `sqrt` function can be found in the `math` module.

**You can test your class using the following code:**

**Toteuta Vector-luokka**

Toteuta `Vector`-luokka, jolla on kaksi attribuuttia: `x` ja `y`. Olio voidaan luoda komennolla `Vector(x, y)`, jolloin `x` ja `y` ovat olion attribuutteja.

Sinun tulee toteuttaa seuraavat dunder-metodit ja ominaisuudet `Vector`-luokalle:

1. `__eq__` (yhtäsuuruus):
   `Vector(x1, y1) == Vector(x2, y2)` palauttaa `True`, jos `x1 == x2` ja `y1 == y2`.

2. `__ne__` (erisuuruus):
   `Vector(x1, y1) != Vector(x2, y2)` palauttaa `True`, jos `x1 != x2` tai `y1 != y2`.

3. `__add__` (yhteenlasku):
   `Vector(x1, y1) + Vector(x2, y2)` palauttaa olion `Vector(x1 + x2, y1 + y2)`.

4. `__sub__` (vähennyslasku):
   `Vector(x1, y1) - Vector(x2, y2)` palauttaa olion `Vector(x1 - x2, y1 - y2)`.

5. `__neg__` (negatiivinen):
   `-Vector(x, y)` palauttaa olion `Vector(-x, -y)`.

6. Toteuta tarvittavat dunder-metodit, jotta sekä `Vector(x, y) * n` että `n * Vector(x, y)` palauttavat olion `Vector(x*n, y*n)`. `n` voi olla joko `int` tai `float`.

7. `length`-ominaisuus:
   Palauttaa vektorin pituuden kaavalla `sqrt(x² + y²)`. `sqrt`-funktio löytyy `math`-moduulista.

**Voit testata luokkaasi seuraavalla koodilla:**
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
print(v2 * 5.5)     # Vector(16.5, 11.0)
print(5.5 * v2)     # Vector(16.5, 11.0)