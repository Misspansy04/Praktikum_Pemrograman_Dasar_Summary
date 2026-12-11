saldo=8000000
def tarik_tunai(pin, nominal):
    result = "gagal"
    global saldo
    if pin=="412261":
        saldo=saldo-nominal
        print("Anda berhasil melakukan tarik tunai senilai", format(nominal))
        print("Sisa saldo yang anda miliki:", format(saldo))
        result = "Sukses!"
    else:
        print("Pin yang anda masukkan salah, coba lagi")
    return result
proses_tarik_tunai = tarik_tunai ("412261", 3000000)
print (proses_tarik_tunai)

