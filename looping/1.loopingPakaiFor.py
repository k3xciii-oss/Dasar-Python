# Melakukan perulangan sebanyak 20 kali, Tapi jika kita menampilkan i nya maka keluar 0 - 19
# Karena Python memulai perulangan dari nol, tapi tetap sebanyak 20 kali perulangan
print('INI yang 0 - 19')
for i in range(20):
    print(i)

# Jika ingin mau menampilkan dari angka 1 - 20 maka kode harus gini:
# Arti dari (1,21) adalah dimulai dari 1 sampai 21 
# Muncul 1 - 20 karena loop python berhenti sebelum 21
print('INI yang 1-20')
for i in range(1,21):
    print(i)
    


# Melakukan loop dengan step
# (1,21,2) artinya adalah mulai dari 1, berakhir sampai 21, dan setiap loop ada 2 lompatan
print('INI yang pakai step')
for i in range(1,21,2):
    print(i)
    