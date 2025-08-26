#!/usr/bin/env python3
"""
Sayı Tahmin Oyunu - Tkinter GUI Sürümü
Çalıştır: python number_guess_gui.py
(Grafik arayüz - Windows / macOS / Linux üzerinde çalışır)
"""

import random
import tkinter as tk
from tkinter import messagebox

class NumberGuessApp:
    def _init_(self, root):
        self.root = root
        self.root.title("Sayı Tahmin Oyunu")
        self.min_val = 1
        self.max_val = 100
        self.secret = random.randint(self.min_val, self.max_val)
        self.attempts = 0
        self.max_attempts = None

        self.build_ui()

    def build_ui(self):
        frm = tk.Frame(self.root, padx=10, pady=10)
        frm.pack()

        tk.Label(frm, text=f"{self.min_val} ile {self.max_val} arasında bir sayı tuttum.").pack()

        subfrm = tk.Frame(frm)
        subfrm.pack(pady=6)
        tk.Label(subfrm, text="Tahmin:").pack(side="left")
        self.entry = tk.Entry(subfrm, width=10)
        self.entry.pack(side="left", padx=6)
        self.entry.bind("<Return>", lambda e: self.check_guess())

        btn_frame = tk.Frame(frm)
        btn_frame.pack(pady=6)
        tk.Button(btn_frame, text="Tahmin Et", command=self.check_guess).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Yeniden Başlat", command=self.reset_game).pack(side="left", padx=4)
        tk.Button(btn_frame, text="Çıkış", command=self.root.quit).pack(side="left", padx=4)

        self.msg_label = tk.Label(frm, text="Başarılar!", fg="blue")
        self.msg_label.pack(pady=6)

        self.stats_label = tk.Label(frm, text=f"Deneme: {self.attempts}")
        self.stats_label.pack()

    def check_guess(self):
        val = self.entry.get().strip()
        if not val:
            self.msg_label.config(text="Lütfen bir sayı gir.", fg="red")
            return
        try:
            guess = int(val)
        except ValueError:
            self.msg_label.config(text="Geçerli bir sayı gir.", fg="red")
            return

        self.attempts += 1
        self.stats_label.config(text=f"Deneme: {self.attempts}")

        if guess == self.secret:
            messagebox.showinfo("Tebrikler!", f"Doğru bildin! Sayı {self.secret} — Deneme: {self.attempts}")
            self.ask_play_again()
        elif guess < self.secret:
            self.msg_label.config(text="Daha yüksek bir sayı söyle.", fg="black")
        else:
            self.msg_label.config(text="Daha düşük bir sayı söyle.", fg="black")

        self.entry.delete(0, tk.END)

        if self.max_attempts and self.attempts >= self.max_attempts:
            messagebox.showinfo("Hak Bitti", f"Hakkın bitti! Tutulan sayı: {self.secret}")
            self.ask_play_again()

    def ask_play_again(self):
        if messagebox.askyesno("Tekrar mı?", "Tekrar oynamak ister misin?"):
            self.reset_game()
        else:
            self.root.quit()

    def reset_game(self):
        # opsiyonel: kullanıcıya min/max girme imkanı ekleyebilirsin
        self.secret = random.randint(self.min_val, self.max_val)
        self.attempts = 0
        self.stats_label.config(text=f"Deneme: {self.attempts}")
        self.msg_label.config(text="Yeni oyun başladı! İyi şanslar.", fg="blue")
        self.entry.delete(0, tk.END)

def main():
    root = tk.Tk()
    app = NumberGuessApp(root)
    root.mainloop()

if _name_ == "_main_":
    main()