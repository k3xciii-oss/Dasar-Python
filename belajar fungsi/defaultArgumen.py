import os
os.system('cls')
#contoh 1
def say_hello(nama = 'Ganteng'):
    print('halo', nama)


say_hello('kevin')
say_hello()
#contoh 2
def sapa_dia (nama,pesan = 'apa kabar'):
    print('Hai',nama,',',pesan)

sapa_dia('Kevin','Hai ganteng')
sapa_dia('Andi')

#contoh 3
def hitung_pangkat(angka, pangkat):
    hasil = angka ** pangkat
    return hasil
print(hitung_pangkat(2,3))

hasil = hitung_pangkat(pangkat=2,angka=5)
print(hasil)

#contoh 4
def fungsi(input1=1,input2=2,input3=3,input4=4):
    hasil = input1 + input2 + input3 + input4
    return hasil

print(fungsi())
print(fungsi(input3=10))