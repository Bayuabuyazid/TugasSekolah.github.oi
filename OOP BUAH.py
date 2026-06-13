class Buah:
    def __init__(self,nama, rasa, harga):
        self.nama = nama
        self.rasa = rasa
        self.harga = harga

    def a(self):
     print("buah ini dimakan")

    
Apel = Buah("apel","manis", 12000)

print(Apel.nama)
print(Apel.rasa)
print(Apel.harga)