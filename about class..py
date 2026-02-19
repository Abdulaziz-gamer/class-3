class Mashina:
    def __init__(self, brend, rangi, tezlik, serial_raqam):
        self.brend = brend
        self.rangi = rangi
        self.tezlik = tezlik
        self.__serial_raqam = serial_raqam

    def malumot(self):
        return f"Brend: {self.brend}\n Rangi: {self.rangi}\n Tezligi: {self.tezlik}"

    def s_number(self):
        return self.__serial_raqam

damas = Mashina("Damas 2", "Oq", 120, "G999000G")
labo = Mashina("Labo", "Qora", 150, "AA999000A")
BMW = Mashina("BMW", "Qora", 450, "ZZ222777Z")

print(damas.malumot())
print(labo.malumot())
print(BMW.malumot())
#--------------------------------------------
print(f" Seriyal raqam: {damas.s_number()}")
print(f" Seriyal raqam: {labo.s_number()}")
print(f" Seriyal raqam: {BMW.s_number()}")