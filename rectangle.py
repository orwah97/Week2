class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_perimeter(self):
        print(2 * (self.length + self.width))

    def calculate_area(self):
        print("Rectangle area = {}".format(self.length * self.width))



bikearea = Rectangle(8, 4)
bikearea.calculate_perimeter()
bikearea.calculate_area()
