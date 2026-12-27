panjang = 12
lebar = 10
luas = panjang * lebar

print("Luas bilik:", luas, "kaki persegi")

if luas <= 120:
    print("Cadangan: 1.0 hp")
elif luas <= 180:
    print("Cadangan: 1.5 hp")
else:
    print("Cadangan: 2.0 hp")