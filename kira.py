panjang = float(input("Panjang bilik (kaki): "))
lebar = float(input("Lebar bilik (kaki): "))
tinggi = float(input("Tinggi siling (kaki): "))
matahari = input("Bilik kena matahari petang? (ya/tidak): ")

luas = panjang * lebar
btu = luas * 65 * (tinggi / 10)
if matahari == "ya":
    btu = btu * 1.1
print("Luas bilik:", luas, "kaki persegi")
print("Anggaran BTU:", round(btu))

if btu <= 9000:
    print("Cadangan: 1.0 hp")
elif btu <= 12000:
    print("Cadangan: 1.5 hp")
elif btu <= 18000:
    print("Cadangan: 2.0 hp")
else:
    print("Cadangan: 2.5 hp ke atas")
