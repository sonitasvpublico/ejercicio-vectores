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
