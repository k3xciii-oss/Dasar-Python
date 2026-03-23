a = 0
b = 1
angka = int(input('Masukkan bilangan Fibonacci ke-: '))

for i in range(angka):
    print(a)
    a,b = b, a+b
