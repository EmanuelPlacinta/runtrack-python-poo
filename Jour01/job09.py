class Produit :
    def __init__(self, nom, prixHT, TVA):
        self.nom = nom
        self.prixHT = prixHT
        self.TVA = TVA

    def CalculerPrixTTC(self):
        prixTotal = float(self.prixHT) + (float(self.prixHT)*float(self.TVA))
        print(f'Total Price : {prixTotal}')

    def display_Name(self):
        print(f'Product name : {self.nom}')

    def display_HT(self):
        print(f'Price HT : {self.prixHT}')

    def display_TVA(self):
        print(f'Taxes : {self.TVA}')

    def change_price(self):
        self.prixHT = input("Chnage item price : ")

    def change_name(self):
        self.nom = input("Chnage item name : ")


produit1 = Produit("Pizza", 5, 0.20)
produit2 = Produit("Tacos", 10.99, 0.20)
produit3 = Produit("SAND", 7.89, 0.20)
produit4 = Produit("Tasty Crousty", 8.99, 0.20)

produit1.display_Name()
produit1.CalculerPrixTTC()
produit1.display_HT()
produit1.display_TVA()

produit1.change_name()
produit1.change_price()
produit1.display_Name()
produit1.CalculerPrixTTC()
produit1.display_HT()
produit1.display_TVA()

