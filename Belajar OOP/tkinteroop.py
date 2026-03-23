import tkinter

main_window = tkinter.Tk()

label1 = tkinter.Label(main_window, text= 'Label 1')
label2 = tkinter.Label(main_window, text= 'Label 2')

tombol1 = tkinter.Button(main_window, text = 'tombol 1')
tombol2 = tkinter.Button(main_window, text = 'tombol 2')

# method position
label1.pack()
label2.pack()
tombol1.pack()
tombol2.pack()
# method menampilkan GUI

main_window.mainloop()