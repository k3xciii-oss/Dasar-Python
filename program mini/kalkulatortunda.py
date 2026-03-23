# - import tkinter
import tkinter as tk

# - buat window

window = tk.Tk()
window.title ('KALKULATOR')
window.geometry('500x500')

# - buat entry
entry = tk.Entry(
    window,
    font=("Arial", 20),
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=(10, 2))

# - buat fungsi klik
def klik(item):
    entry.insert(tk.END,str(item))

# - Buat fungsi hitung
def hitung():
    try:
        ekspresi = entry.get()
        hasil = eval(ekspresi)
        entry.delete(0, tk.END)
        entry.insert(0, hasil)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Tombol angka
tk.Button(window, text='1', command= lambda: klik(1)).grid(row=1, column=0)
tk.Button(window, text='2', command= lambda: klik(2)).grid(row=1, column=1)
tk.Button(window, text='3', command= lambda: klik(3)).grid(row=1, column=2)


tk.Button(window, text='4', command= lambda: klik(4)).grid(row=2, column=0)
tk.Button(window, text='5', command= lambda: klik(5)).grid(row=2, column=1)
tk.Button(window, text='6', command= lambda: klik(6)).grid(row=2, column=2)

tk.Button(window, text='7', command= lambda: klik(7)).grid(row=3, column=0)
tk.Button(window, text='8', command= lambda: klik(8)).grid(row=3, column=1)
tk.Button(window, text='9', command= lambda: klik(9)).grid(row=3, column=2)

tk.Button(window, text='0', command= lambda: klik(0)).grid(row=4, column=1)

tk.Button(window, text='+', command= lambda: klik('+')).grid(row=1, column=3)
tk.Button(window, text='-', command= lambda: klik('-')).grid(row=2, column=3)
tk.Button(window, text='*', command= lambda: klik('*')).grid(row=3, column=3)
tk.Button(window, text='/', command= lambda: klik('/')).grid(row=4, column=3)

tk.Button(window, text='=', command=hitung).grid(row=5, column=3)




window.mainloop()