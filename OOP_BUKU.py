class LKS:
    def __init__ (self):
        self.penerbit = ""
        self.penulis = ""
    
    def dibaca(self):
        print("Buku ini dibaca")


LKS1 = LKS()
LKS1.penerbit = "Erlangga"
LKS1.penulis = "Andi Saputra"

print(f'Penerbit: {LKS1.penerbit} dan Penulis: {LKS1.penulis}')

LKS2 = LKS()
LKS2.penerbit = "Bayu Anggara"
LKS2.penulis = "Fania Rizky"

print(f'Penerbit: {LKS2.penerbit} dan Penulis: {LKS2.penulis}')
        
def simpan_data():
    print("Data berhasil disimpan")