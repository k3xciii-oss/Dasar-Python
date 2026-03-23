import os

os.system('cls')




nama = input('Masukkan nama siswa: ')   
nilai1 = float(input('Masukkan nilai pertama siswa: '))
nilai2 = float(input('Masukkan nilai kedua siswa: '))
nilai3 = float(input('Masukkan nilai ketiga siswa: '))

rata = (nilai1 + nilai2 + nilai3)/3
if rata >=90:
    grade = 'A'
elif rata >=80:
    grade = 'B'
elif rata >=70:
    grade = 'c'
elif rata >=60:
    grade = 'D'
else:
    grade = 'E'

# Header tabel
print('====================================================')
print('Nama\t nilai1\t nilai2\t nilai3\t rata-rata\t grade')
print('====================================================\n')
print(f'{nama}\t {nilai1}\t {nilai2}\t {nilai3}\t {rata}\t {grade}')



print('====================================================')
