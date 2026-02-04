class Operation:
    def __init__(self, nombre1, nombre2):
        self.nombre1 = nombre1
        self.nombre2 = nombre2
    
    def addition(self) :
        resultat = self.nombre1 + self.nombre2
        print(f'La somme des deux nombre est : {resultat}')

        
Numbers = Operation(12, 3)


print(f'Le nombre 1 est : {Numbers.nombre1}')
print(f'Le nombre 2 est : {Numbers.nombre2}')
Numbers.addition()
