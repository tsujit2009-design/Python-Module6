class Rectangle:
    def __init__(self, length=10, breadth=6):
        self.__length = length
        self.__breadth = breadth
        print("Length:", self.__length)
        print("Breadth:", self.__breadth)


rect = Rectangle()
