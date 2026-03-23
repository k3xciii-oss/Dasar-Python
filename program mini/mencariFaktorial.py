n = int(input('Masukkan angka: '))
hasil = 1

for i in range(1,n+1):
    hasil = hasil * i

print('Faktorial dari ', n , ' adalah ', hasil)