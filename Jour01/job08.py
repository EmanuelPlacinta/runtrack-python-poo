class Cercle:
    def __init__(self, rayon):
        self.rayon = rayon
 
    def afficherInfos(self):
        print(f'Voici le rayon du cercle : {self.rayon}')

    def change_rayon(self):
        self.rayon = int(input("Nouveau rayon : "))

    def circonference(self):
        circo = 2*3.14*int(self.rayon) 
        print (f'Voici la circonference {circo}')
    
    def aire(self):
        air = 3.14 * int(self.rayon) **2
        print(f'Voici l aire {air}')
    
    def diametre(self):
        diam = 2 * int(self.rayon) 
        print( f'Voici le diametre {diam}')

cercle1 = Cercle(5)

cercle1.afficherInfos()
cercle1.circonference()
cercle1.aire()
cercle1.diametre()

cercle1.afficherInfos()
cercle1.circonference()
cercle1.aire()
cercle1.diametre()

