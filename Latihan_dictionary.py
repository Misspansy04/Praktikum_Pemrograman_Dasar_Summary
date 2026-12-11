Nilai_UTS ={"Mady" : 8, "Roger" : 5, "Paul" : 6, "Lucy" : 7}
Hari_kedua = {"Ken":8, "Andrea":7,"Smith":6}
print(Nilai_UTS)
print(Hari_kedua)
Nilai_UTS.update(Hari_kedua)
print(Nilai_UTS)

Nilai_UTS['Roger'] = 8
Nilai_UTS['Paul'] = 8
Nilai_UTS['Smith'] = 8
print(Nilai_UTS)

for nama, nilai in Nilai_UTS.items():
    if nilai >= 8:
        print ("{} mempunyai nilai: {}". format(nama, nilai))








