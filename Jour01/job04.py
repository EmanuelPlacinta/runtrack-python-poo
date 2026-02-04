class Operation:
    def __init__(self, nombre1, nombre2):
        self.nombre1 = nombre1
        self.nombre2 = nombre2
    
    def addition(self) :
        resultat = self.nombre1 + self.nombre2
        print(f'La somme des deux nombre est : {resultat}')

class Personne:
    def __init__(self, nom , prenom):
        self.nom = nom 
        self.prenom = prenom

    def se_presenter(self):
        print(f'Voici {self.nom} {self.prenom}')




Numbers = Operation(12, 3)
Personne1 = Personne("John", "Doe")
Personne2 = Personne("Jean", "Dupond")


print(f'Le nombre 1 est : {Numbers.nombre1}')
print(f'Le nombre 2 est : {Numbers.nombre2}')
Numbers.addition()
Personne1.se_presenter()
Personne2.se_presenter()



