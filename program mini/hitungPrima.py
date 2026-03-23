# PUNYA PAK DIAN

def isPrima(num):
    fp = 0
    for i in range(1, num + 1):
        if num % i == 0:
            fp += 1

    if fp == 2:
        return True
    else:
        return False


# menghitung bilangan prima antara 1 - 100
for angka in range(1, 101):
    if isPrima(angka):
        print(angka)