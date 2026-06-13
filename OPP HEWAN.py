class Buah:
    def __init__(self,nama, rasa, harga):
        self.nama = nama
        self.rasa = rasa
        self.harga = harga

    def a(self):
     print("buah ini dimakan")

    
Apel = Buah("apel","manis", 1200)



class Hewan:
   def __init__(self,Gajah , berat, tinggi, kulit ):
       self.Gajah = Gajah
       self.berat = berat
       self.tinggi = tinggi
       self.kulit = kulit


   def b(self):
      print("tentenag hewan tersebut")


Gajah = Hewan ("Gajah","1 meter", "10kg", "abu-abu")

Gajah.b()

print(Gajah.Gajah)
print(Gajah.berat)
print(Gajah.tinggi)
print(Gajah.kulit)
     