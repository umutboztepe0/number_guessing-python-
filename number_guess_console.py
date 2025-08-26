#!/usr/bin/env python3
"""
Sayı Tahmin Oyunu - Konsol Sürümü
Kolay, öğretici. Python 3.x ile çalışır.
Çalıştır: python number_guess_console.py
"""

import random

def play_game(min_val=1, max_val=100, max_attempts=None):
    secret = random.randint(min_val, max_val)
    attempts = 0

    print(f"Sayı Tahmin Oyununa hoş geldin! {min_val} ile {max_val} arasında bir sayı tuttum.")
    if max_attempts:
        print(f"Maksimum deneme sayısı: {max_attempts}")
    print("Tahmin ederek doğru sayıyı bulmaya çalış.\n")

    while True:
        try:
            guess = input("Tahminini gir (çıkmak için 'q'): ").strip().lower()
            if guess == 'q':
                print(f"Vazgeçtin. Tutulan sayı: {secret}")
                return False, attempts
            guess_num = int(guess)
        except ValueError:
            print("Lütfen bir sayı gir veya çıkmak için 'q' yaz.")
            continue

        attempts += 1

        if guess_num < min_val or guess_num > max_val:
            print(f"Lütfen {min_val} ile {max_val} arasında bir sayı gir.")
            continue

        if guess_num == secret:
            print(f"Tebrikler! Doğru bildin. Sayı {secret} — Deneme sayısı: {attempts}")
            return True, attempts
        elif guess_num < secret:
            print("Daha büyük bir sayı söyle.")
        else:
            print("Daha küçük bir sayı söyle.")

        if max_attempts and attempts >= max_attempts:
            print(f"Hakkın bitti! Tutulan sayı: {secret}")
            return False, attempts

def main():
    print("=== SAYI TAHMİN OYUNU ===")
    while True:
        try:
            min_v = int(input("Minimum değer (varsayılan 1): ") or 1)
            max_v = int(input("Maksimum değer (varsayılan 100): ") or 100)
            if min_v >= max_v:
                print("Minimum, maksimumdan küçük olmalı. Tekrar dene.")
                continue
            break
        except ValueError:
            print("Lütfen geçerli bir sayı gir.")

    try:
        max_at = input("Maks deneme sayısı (opsiyonel, boş geçebilirsin): ").strip()
        max_at = int(max_at) if max_at else None
    except ValueError:
        max_at = None

    wins = 0
    plays = 0
    while True:
        ok, att = play_game(min_v, max_v, max_at)
        plays += 1
        if ok:
            wins += 1
        again = input("\nTekrar oyna? (e/h): ").strip().lower()
        if again != 'e':
            break

    print(f"\nOyun bitti. Toplam oyun: {plays} — Kazanma: {wins}")
    print("Görüşürüz!")

if _name_ == "_main_":
    main()