total = int(input('Masukkan total belanja: '))
member = input('Apakah ada kartu member (Y/T)? ')
diskon = 0
if member == 'y' or member =='Y':
    premium = input('Apakah kartu member anda premium (Y/T)? ')
    if premium == 'y' or premium == 'Y':
        diskon = 0.2

    else:
        diskon = 0.1
else:
    diskon = 0



totalDiskon = total * diskon
totalHarga = total - totalDiskon

print('Total harga setelah diskon: ', totalHarga)
print('Total diskon: ', totalDiskon)


