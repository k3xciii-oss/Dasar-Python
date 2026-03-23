# modul matematika

def tambah(*args):
    hasil = 0
    for data in args:
        hasil += data
    return hasil

def kali(*args):
    hasil = 1
    for data in args:
        hasil *= data
    return hasil

def pangkat(n:int):
    return lambda x: x ** n


pertambahan = tambah(4,5)
print(pertambahan)
perkalian = kali(9,2)
print(perkalian)
perpangkatan = pangkat(7)
print(perpangkatan)