import geometry_utils

def main():
    shape = input("Enter shape (circle, rectangle, triangle): ").lower()

    try:

        area_functions = {
            "circle": geometry_utils.circle_area,
            "rectangle": geometry_utils.rectangle_area,
            "triangle": geometry_utils.triangle_area
        }

        if shape not in area_functions:
            raise ValueError("Invalid shape selected.")

        if shape == "circle":
            r = float(input("Enter radius: "))
            area = area_functions[shape](r)

        elif shape == "rectangle":
            w = float(input("Enter width: "))
            h = float(input("Enter height: "))
            area = area_functions[shape](w, h)

        elif shape == "triangle":
            b = float(input("Enter base: "))
            h = float(input("Enter height: "))
            area = area_functions[shape](b, h)

        print(f"Calculated area: {area:.2f}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()