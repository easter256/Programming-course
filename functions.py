def compute_area_square(side):
    """
    Calculates the area of a square
    """
    return side * side
def compute_area_rectangle(length, width):
    """
    Calculates the area of a rectanle
    """
    return length * width
    
def compute_area_circle(radius):
    """
    Calculates the area of a circle
    """
    return 3.14159 * (radius * radius)
choice = None

while choice != "quit":
    choice = input("Which shape do you have? ").lower()
    if choice == "square":
        x = float(input("What is the length of the side? "))
        if x < 0:
            print("[Please, enter a valid number!]")
            x = float(input("What is the length of the side? "))
            area = compute_area_square(x)
            print(f"The area of the square is {area:.2f}")
        else:
            area = compute_area_square(x)
            print(f"The area of the square is {area:.2f}")
        
    elif choice == "rectangle":
        x = float(input("What is the length of the rectangle? "))
        y = float(input("What is the width of the rectangle? "))
        
        if x < 0 or y < 0:
            print("[Please, Enter a valid number!]")
            x = float(input("What is the length of the rectangle? "))
            y = float(input("What is the width of the rectangle? "))
            area = compute_area_rectangle(x, y)
            print(f"The area of the rectangle is {area:.2f}")
        else:
            area = compute_area_rectangle(x, y)
            print(f"The area of the rectangle is {area:.2f}")
    elif choice == "circle":
        value = float(input("What is the radius of the circle? "))
        if value < 0:
            print("[Please, Enter a valid number!]")
            value = float(input("What is the radius of the circle? "))
            area = compute_area_circle(value)
            print(f"The area the circle is {area:.3f}") 
        else:
            area = compute_area_circle(value)
            print(f"The area the circle is {area:.3f}") 
    elif choice != "quit":
        print("[Invalid Choice!]")