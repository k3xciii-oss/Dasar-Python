# GUI (GRAPHICAL USER INTERFACE)

import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# Init
window = tk.Tk()
window.configure(bg='white')
window.geometry('300x300')
window.resizable(False,False)
window.title('Sapa Dia! ')
# Variable dan fungsi
NAMA_DEPAN = tk.StringVar()
NAMA_BELAKANG = tk.StringVar()

def tombol_click():
    '''fungsi ini di panggil oleh tombol'''
    pesan = 'Halo',NAMA_DEPAN.get(),NAMA_BELAKANG.get(),'GANTENG'
    showinfo(title='Anzzay',message=pesan)


# Frame input
input_frame = ttk.Frame(window)
# Penempatan Grid, Pack, Place
input_frame.pack(padx=10,pady=10,fill='x',expand=True)

# komponen 
# 1 label nama depan
label_depan = ttk.Label(input_frame,text='Nama Depan')
label_depan.pack(padx=10,pady=10,fill='x',expand=True)
# 2 entry nama depan

nama_depan_entry = ttk.Entry(input_frame,textvariable=NAMA_DEPAN)
nama_depan_entry.pack(padx=10,fill='x',expand=True)
# 3 label nama belakang
label_belakang = ttk.Label(input_frame,text='Nama Belakang')
label_belakang.pack(padx=10,pady=10,fill='x',expand=True)
# 4 entry nama belakang

nama_belakang_entry = ttk.Entry(input_frame,textvariable=NAMA_BELAKANG)
nama_belakang_entry.pack(padx=10,fill='x',expand=True)
# 5 TOMBOL

tombol_sapa = ttk.Button(input_frame,text='sapa',command=tombol_click)
tombol_sapa.pack(fill='x',expand=True,padx=10,pady=10)

# Main loop 
window.mainloop()