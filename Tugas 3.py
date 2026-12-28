from abc import ABC, abstractmethod

class Kendaraan(ABC):

    ujicoba = "Lolos Test Ketahanan"

    def __init__(self, merek, kecepatan, harga):
        self.merek = merek
        self._kecepatan = kecepatan
        self.harga = harga

# Property
    @property
    def kecepatan(self):
        return self._kecepatan

# Class Method
    @classmethod
    def uji(cls):
        return cls.ujicoba

# Static Method
    @staticmethod
    def aturan():
        return "Wajib bayar pajak :)"

# Abstract Method
    @abstractmethod
    def tipekendaraan(self):
        pass


class Picup_truck(Kendaraan):
    def tipekendaraan(self):
        return f"{self.merek} adalah pickup Truck, mobil dengan kabin depan dan bak terbuka untuk mengangkut barang."
class Sedan(Kendaraan):
    def tipekendaraan(self):
        return f"{self.merek} adalah Sedan, jenis mobil penumpang yang memiliki tiga bagian utama: ruang mesin (depan), kabin penumpang (tengah),\ndan bagasi (belakang) yang terpisah dari kabin."
class Suv(Kendaraan):
    def tipekendaraan(self):
        return f"{self.merek} adalah SUV, jenis mobil dengan bodi tinggi, ground clearance relatif tinggi,\ndan cocok untuk berbagai kondisi jalan."


# objek
mobil = Picup_truck("Toyota Tacoma", 171, 586)
mobil2 = Sedan("Honda Civic", 180, 699)
mobil3 = Suv("Toyota Fortuner", 180, 584)



print("\nMerek\t\t:", mobil.merek)
print("Kecepatan\t:", mobil.kecepatan,"Km/h","\nHarga\t\t:", mobil.harga,"jt")
print(mobil.tipekendaraan())
print(Kendaraan.uji())
print(Kendaraan.aturan(),"\n")


print("\nMerek\t\t:", mobil2.merek)
print("Kecepatan\t:", mobil2.kecepatan,"Km/h","\nHarga\t\t:", mobil2.harga,"jt")
print(mobil2.tipekendaraan())
print(Kendaraan.uji())
print(Kendaraan.aturan(),"\n")


print("\nMerek\t\t:", mobil3.merek)
print("Kecepatan\t:", mobil3.kecepatan,"Km/h","\nHarga\t\t:", mobil3.harga,"jt")
print(mobil3.tipekendaraan())
print(Kendaraan.uji())
print(Kendaraan.aturan(),"\n")

print("\n")