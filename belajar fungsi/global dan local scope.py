import os
os.system('cls')

nama_global = 'Kevin' # ini variable global
# access variabl dalam fungis
def fungsi1():
    print('fungsi menampilkan ',nama_global)

fungsi1()

#akses variable global dalam loop

for i in range(0,5):
    print('loop',i,nama_global)

#Percabangan
if True:
    print('if menampilkan ',nama_global)

#contoh variable local scope
def fungsi2():
    nama_local = 'Budi' # ini variable local
    
fungsi2()

#contoh penggunaan 

#Contoh 1 penggunaan akses variable
def say_kevin():

    print('Hello',nama)

nama = 'kevin'
say_kevin()

#contoh 2 merubah variable global
angka = 0 
name = 'najwa'

def ubah(nilai_baru,nama_baru):
    global angka # Fungsi ini mendapatkan akses merubah global angka 
    global name
    angka = nilai_baru
    name = nama_baru

print('sebelum',angka,name)
ubah(10,'rafael')
print('sesudah',angka,nama)