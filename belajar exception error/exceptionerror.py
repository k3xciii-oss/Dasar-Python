# exception akan terjadi saat program
# mengalami error saat runtime

# contoh sederhana untuk menangkap exception
from math import nan

# input_user = int(input('Masukkan angka: '))
# hasil = None
# try:
#     hasil = 10/input_user
# except:
#     print('input tidak boleh nol ')

# print('hasil = ',hasil)

# contoh di aplkasi

while(True):
    angka = int(input('Masukkan angka: '))
    try:
        hasil = 10/angka
        print('hasil = ',hasil)
        isdone = input('lanjutkan (y/n) ')
        if isdone == 'n':
            break
    except:
        print('pembagi nol, silahkan masukkan input lagi')

print('Akhir dari program')


# contoh aplikasi membuat file data.txt

try:
    with open('data5.txt','r') as file:
            print(file.read())
except:
    print('file data5.txt tidak ditemukan, membuat file baru')
    with open('data5.txt','w',encoding='utf-8') as file:
        file.write('file baru')
        

print('Akhir dari program 2')
        