import math

def circle_area(radius):
    try:
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        return math.pi * radius ** 2
    except TypeError:
        raise TypeError("Radius must be a number.")

def circle_perimeter(radius):
    if radius <= 0:
        raise ValueError("Radius must be positive.")
    return 2 * math.pi * radius

def rectangle_area(width, height):
    return width * height

def rectangle_perimeter(width, height):
    return 2 * (width + height)

def triangle_area(base, height):
    return 0.5 * base * height