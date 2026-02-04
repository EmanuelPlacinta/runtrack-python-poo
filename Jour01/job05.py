class Point:
    def __init__(self, x ,y):
        self.x = x
        self.y = y

    def coo(self):
        print(f'Les coordonnes sont : {self.x}, {self.y}')
    
    def display_X(self):
        print(f'Voici X : {self.x}')

    def display_Y(self):
        print(f'Voici Y : {self.y}')

    def change_X(self):
       self.x = int(input("Nouveau X : "))

    def change_Y(self):
       self.y = int(input("Nouveau Y : "))

xy = Point(60, 45)

xy.coo()
xy.display_X()
xy.display_Y()

xy.change_X()
xy.change_Y()

xy.coo()
xy.display_X()
xy.display_Y()