class DataPribadi:
    def __init__(self, nama, kelas, nim, jurusan, fakultas, kampus):
        self.nama = nama
        self.kelas = kelas
        self.nim = nim
        self.jurusan = jurusan
        self.fakultas = fakultas
        self.kampus = kampus

    def tampilkan(self):
        print("=== Data Pribadi ===")
        print(f"Nama      : {self.nama}")
        print(f"Kelas     : {self.kelas}")
        print(f"NIM       : {self.nim}")
        print(f"Jurusan   : {self.jurusan}")
        print(f"Fakultas  : {self.fakultas}")
        print(f"Kampus    : {self.kampus}")


# Membuat objek
data1 = DataPribadi(
    "Lutviana Dwi Jannati",
    "2024A",
    "24091397013",
    "Manajemen Informatika",
    "Fakultas Vokasi",
    "Universitas Negeri Surabaya"
)

# Tampilkan data
data1.tampilkan()