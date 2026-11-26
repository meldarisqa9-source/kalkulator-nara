
import math

hitung = input("Masukkan perhitungan: ")
bagian = hitung.split()

tabel = {
    "sin": {
        0: "0", 30: "1/2", 45: "1/2√2",
        60: "1/2√3", 90: "1",
        120: "1/2√3", 135: "1/2√2",
        150: "1/2", 180: "0",
        210: "-1/2", 225: "-1/2√2",
        240: "-1/2√3", 270: "-1",
        300: "-1/2√3", 315: "-1/2√2",
        330: "-1/2", 360: "0"
    },

    "cos": {
        0: "1", 30: "1/2√3", 45: "1/2√2",
        60: "1/2", 90: "0",
        120: "-1/2", 135: "-1/2√2",
        150: "-1/2√3", 180: "-1",
        210: "-1/2√3", 225: "-1/2√2",
        240: "-1/2", 270: "0",
        300: "1/2", 315: "1/2√2",
        330: "1/2√3", 360: "1"
    },

    "tan": {
        0: "0", 30: "1/3√3", 45: "1",
        60: "√3", 90: "Tidak terdefinisi",
        120: "-√3", 135: "-1",
        150: "-1/3√3", 180: "0",
        210: "1/3√3", 225: "1",
        240: "√3", 270: "Tidak terdefinisi",
        300: "-√3", 315: "-1",
        330: "-1/3√3", 360: "0"
    }
}

try:
    if len(bagian) == 2:
        opr, bil = bagian
        bil = float(bil)
        sudut = bil % 360

        if opr in tabel:
            if sudut in tabel[opr]:
                hasil = tabel[opr][sudut]
            else:
                hasil = round(
                    getattr(math, opr)(
                        math.radians(bil)
                    ), 6
                )
        else:
            hasil = "Operator tidak valid!"

    elif len(bagian) == 3:
        bil1, opr, bil2 = bagian

        bil1 = float(bil1)
        bil2 = float(bil2)

        if opr == "+":
            hasil = bil1 + bil2
        elif opr == "-":
            hasil = bil1 - bil2
        elif opr == "*":
            hasil = bil1 * bil2
        elif opr == "/":
            hasil = bil1 / bil2
        elif opr == "%":
            hasil = bil1 % bil2
        else:
            hasil = "Operator tidak valid!"

    else:
        hasil = "Format perhitungan salah!"

    if isinstance(hasil, float) and hasil.is_integer():
        hasil = int(hasil)

except ZeroDivisionError:
    hasil = "Tidak bisa dibagi dengan nol!"

except ValueError:
    hasil = "Masukkan angka yang valid!"

print("Hasil:", hasil)

