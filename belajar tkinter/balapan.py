import tkinter as tk
import random

# =====================
# KONFIGURASI
# =====================
WIDTH = 600
HEIGHT = 400
FINISH_Y = 50
kecepatan = 8
jalan = True

# =====================
# WINDOW
# =====================
window = tk.Tk()
window.title("🏎️ Game Balapan Mobil")
window.resizable(False, False)

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="gray20")
canvas.pack()

# =====================
# LINTASAN
# =====================
canvas.create_rectangle(100, 0, 500, HEIGHT, fill="gray40")
canvas.create_line(100, 0, 100, HEIGHT, fill="white", width=3)
canvas.create_line(500, 0, 500, HEIGHT, fill="white", width=3)
canvas.create_line(100, FINISH_Y, 500, FINISH_Y, fill="yellow", width=4)

canvas.create_text(300, FINISH_Y - 15, text="FINISH", fill="yellow", font=("Arial", 12, "bold"))

# =====================
# MOBIL
# =====================
mobil_kamu = canvas.create_rectangle(260, 320, 300, 370, fill="blue")
mobil_lawan = canvas.create_rectangle(340, 320, 380, 370, fill="red")

# =====================
# FUNGSI GERAK
# =====================
def gas(event=None):
    if jalan:
        canvas.move(mobil_kamu, 0, -kecepatan)

def kiri(event=None):
    if jalan:
        canvas.move(mobil_kamu, -10, 0)

def kanan(event=None):
    if jalan:
        canvas.move(mobil_kamu, 10, 0)

def gerak_lawan():
    if not jalan:
        return

    canvas.move(mobil_lawan, 0, -random.randint(3, 6))
    cek_menang()
    window.after(200, gerak_lawan)

def cek_menang():
    global jalan
    x1, y1, x2, y2 = canvas.coords(mobil_kamu)
    lx1, ly1, lx2, ly2 = canvas.coords(mobil_lawan)

    if y1 <= FINISH_Y:
        jalan = False
        canvas.create_text(300, 200, text="🏆 KAMU MENANG!", fill="cyan", font=("Arial", 20, "bold"))

    elif ly1 <= FINISH_Y:
        jalan = False
        canvas.create_text(300, 200, text="💀 KAMU KALAH!", fill="red", font=("Arial", 20, "bold"))

# =====================
# KONTROL KEYBOARD
# =====================
window.bind("<Up>", gas)
window.bind("<Left>", kiri)
window.bind("<Right>", kanan)

# =====================
# START
# =====================
gerak_lawan()
window.mainloop()
