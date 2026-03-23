import os
os.system('cls')

def hello_world():
    print("Hello, World!")
    print('kepada kevin')
    print('dan juga kepada andi')

hello_world()

def matematika():
    a = int(input('Masukkan angka pertama: '))
    b = int(input('Masukkan angka kedua: '))
    operator = input('Masukkan operator (+, -, *, /): ')
    if operator == '+':
        hasil = a + b
        print('Hasilnya adalah:', hasil)
    elif operator == '-':
        hasil = a - b
        print('Hasilnya adalah:', hasil)
    elif operator == '*':
        hasil = a * b
        print('Hasilnya adalah:', hasil)
    elif operator == '/':
        if b != 0:
            hasil = a / b
            print('Hasilnya adalah:', hasil)
        else:
            print("Error: Pembagian dengan nol tidak diperbolehkan.")
            return
    else:
        print("Operator tidak valid.")
        return

matematika()

