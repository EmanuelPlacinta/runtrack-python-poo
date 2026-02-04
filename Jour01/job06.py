class Animal :

    def __init__(self):
        self.age = 0
        self.prenom = " "
        
    def age_changer(self):
        self.age += 1

    def name(self, nom):
        self.prenom = nom

animal = Animal()
print(f'Age animal : {animal.age} ')

animal.age_changer()
print(f'Age animal : {animal.age} ')

animal.name("Luna")
print(f'Nom animal : {animal.prenom}')