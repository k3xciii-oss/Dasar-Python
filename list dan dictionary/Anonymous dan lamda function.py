import os
os.system('cls')

def f_kuadrat(angka):
    return angka**2

print(f'hasil kuadrat adalah: {f_kuadrat(5)}')


kuadrat = lambda angka:angka**2
print(f'hasil lambda {kuadrat(5)}')

pangkat = lambda num,pow : num**pow
print(f'hasil pangkat: {pangkat(3,2)}')

#sorting dengan list
data_list = ['kevin','budi','andi','susi']
data_list.sort()
print(f'SORTED LIST: {data_list}')
def panjang_nama(nama):
    return len(nama)

data_list.sort(key=len)
print(f'sorted list by len {data_list}')

#sort dengan lambda
data_list = ['kevin','budi','andi','susi']
data_list.sort(key=lambda nama:len(nama))
print(f'sorted list by lambda {data_list}')

#filter
data_angka = [1,2,3,4,5,6,7,8,9,10]
def kurang_dari_lima(angka):
    return angka < 5


data_angka_baru = list(filter(kurang_dari_lima, data_angka))
data_angka_baru = list(filter(lambda x:x<7,data_angka))

print(data_angka_baru)
#kasus genap
data_genap = list(filter(lambda x:(x%2==0),data_angka))
print(data_genap)

#kasus ganjil
data_ganjil = list(filter(lambda x:(x%2==1),data_angka))
print(data_ganjil)

#kelipatan tiga
data_kelipatan3 = list(filter(lambda x:(x%3==0),data_angka))
print(data_kelipatan3)

#anonymous function
#currying <- Haskel curry
def pangkat(angka,n):
    hasil = angka**n
    return hasil

data_hasil = pangkat(5,3)
print(f'hasil pangkat adalah: {data_hasil}')

def pangkat(n):
    return lambda angka:angka**n

pangkat2 = pangkat(2)
pangkat3 = pangkat(3)
print(f'pangkat 2 = {pangkat3(3)}')
print(f'pangkat bebas = {pangkat(4)(2)}')