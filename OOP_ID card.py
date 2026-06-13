class Siswa:
    def __init__(self):
        
        self.nama = ""
        self.umur = ""
        self.agama = ""

    def absen(self, daftar_siswa):
        print("=== SISTEM ABSENSI SCANNER ===")
        input_id = input("Scan Kartu Absen (Masukkan ID): ")
        
        
        ditemukan = False

        for s in daftar_siswa:
            if s["idcard"] == input_id:
                print("\n✅ ABSENSI BERHASIL")
                print(f"Nama   : {s['nama']}")
                print(f"Umur   : {s['umur']}")
                print(f"Agama  : {s['agama']}")
                print(f"Status : Sudah Absen")
                ditemukan = True
                break 
        
        if not ditemukan:
            print("\n❌ Siswa belum absen / ID tidak terdaftar!")

data = [
    {"nama": "Bayu", "umur": "16", "agama": "Islam", "idcard": "789"},
    {"nama": "Anisa", "umur": "16", "agama": "Islam", "idcard": "456"}
]
 

siswa = Siswa()
siswa.absen(data)