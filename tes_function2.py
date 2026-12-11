saldo=8000000
def transfer_uang(pin, norek, nominal):
    result = "gagal"
    global saldo
    if pin=="412261" and  norek=="1234567890":
        saldo-=nominal
        print("Anda berhasil melakukan tranfer ke {} senilai {}". format(norek, nominal))
        print("Sisa saldo yang anda miliki: {}".format(saldo))
        result = "Sukses!"
    else:
        print("Nomor rekening yang anda masukkan salah, coba lagi")
    return result
proses_transfer_uang = transfer_uang ("412261", "1234567890", 3000000)
print (proses_transfer_uang)