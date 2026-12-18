class Organizm:
    def __init__(self, nazwa, rodzaj):
        self.nazwa = nazwa 
        self.rodzaj = rodzaj
    def opisz(self):
        return (f"Nazwa organizmu to {self.nazwa} i należy do rodzaju {self.rodzaj}.")
    @staticmethod
    def transkrybuj(sekwencja):
        return sekwencja.replace ("T", "U")

RNA = Organizm.transkrybuj("ATGCTG")

class Bakteria(Organizm):
    def __init__(self, nazwa, rodzaj, kształt):
        super().__init__(nazwa, rodzaj)
        self.kształt = kształt
    def opisz(self):
        opis_podstawowy= super().opisz()
        return (f"{opis_podstawowy} A jej kształt jest {self.kształt}")


bakteria = Bakteria("Escherichia coli", "pałeczka","Podłużny")
bakteria1 = Bakteria("Staphylococcus aureus", "ziarniak", "kulisty")
bakteria2 = Bakteria("Clostridium tetani", "laseczka", "cylindryczny" )
bakteria3 = Bakteria ("Treponema pallidum", "krętek", "spiralny") 

print(bakteria.opisz(), bakteria1.opisz(), bakteria2.opisz(), bakteria3.opisz(), sep="\n")
print(RNA)


