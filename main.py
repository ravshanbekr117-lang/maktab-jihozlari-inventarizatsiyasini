import csv

# 1. Oddiy klasslar (OOP talabi uchun)
class Jihoz:
    def __init__(self, inventar_raqami, nomi, holati):
        self.inventar_raqami = inventar_raqami
        self.nomi = nomi
        self.holati = holati


class Xona:
    def __init__(self, raqami, nomi):
        self.raqami = raqami
        self.nomi = nomi
        self.jihozlar = []


# 2. Ma'lumotlarni tayyorlash
xonalar = [
    Xona("101", "Informatika xonasi"),
    Xona("204", "Fizika xonasi"),
]

xonalar[0].jihozlar = [
    Jihoz("INV-001", "Kompyuter", "soz"),
    Jihoz("INV-002", "Proyektor", "ta'mirda"),
    Jihoz("INV-003", "Printer", "yaroqsiz"),
]

xonalar[1].jihozlar = [
    Jihoz("INV-004", "Ostsilograf", "soz"),
    Jihoz("INV-005", "Tarozi", "ta'mirda"),
]

# 3. CSV faylga yozish (oddiy sikl bilan)
fayl_nomi = "maktab_inventari.csv"
with open(fayl_nomi, "w", newline="", encoding="utf-8") as f:
    yozuvchi = csv.writer(f)
    yozuvchi.writerow(["xona_raqami", "xona_nomi", "inventar_raqami", "jihoz_nomi", "holati"])

    for xona in xonalar:
        for jihoz in xona.jihozlar:
            yozuvchi.writerow([
                xona.raqami,
                xona.nomi,
                jihoz.inventar_raqami,
                jihoz.nomi,
                jihoz.holati,
            ])

# 4. CSV fayldan o'qib, hisobot chiqarish (oddiy sikl bilan)
soz = 0
tamirda = 0
yaroqsiz = 0

print("=== MAKTAB JIHOZLARI HISOBOTI ===")
with open(fayl_nomi, "r", encoding="utf-8") as f:
    oquvchi = csv.DictReader(f)
    for qator in oquvchi:
        holat = qator["holati"]
        print(
            f"Xona {qator['xona_raqami']} ({qator['xona_nomi']}) | "
            f"[{qator['inventar_raqami']}] {qator['jihoz_nomi']} -> {holat}"
        )

        if holat == "soz":
            soz += 1
        elif holat == "ta'mirda":
            tamirda += 1
        elif holat == "yaroqsiz":
            yaroqsiz += 1

print("\n=== XULOSA ===")
print(f"Soz: {soz} ta")
print(f"Ta'mirda: {tamirda} ta")
print(f"Yaroqsiz: {yaroqsiz} ta")
