#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Komik Sonsuz Bekleme Makinesi
Dünyanın en ciddi ve en absürt bekleme simülasyonu.
Gerçekten çalışır. Gerçekten hiçbir şey yapmaz.
"""

import time
import random

mesajlar = [
    "Bekleniyor...",
    "Hâlâ bekleniyor...",
    "Lütfen bekleyiniz, sistem çok meşgul (uyuyor).",
    "Onay süreci devam ediyor. Tahmini süre: sonsuz.",
    "Bu arada, demokrasinin en güzel yanı herkesin eşit beklemesidir.",  # gizli politik mesaj: eşitlik
    "Kahve bitti. Beklemeye devam.",
    "Evren genişliyor. Biz bekliyoruz.",
    "Bir sonraki mesaj da aynı şeyi söyleyecek. Bekle.",
    "İlerleme: %0.0001 (tahmini)",
    "Hata: Bekleme tamamlanamadı. Tekrar deneniyor...",
]

def sonsuz_bekle():
    print("=== KOMİK SONSUZ BEKLEME MAKİNESİ BAŞLATILDI ===")
    print("Bu program asla bitmeyecek. Buna hazır mısın?")
    print("Hazır değilsen de başladı zaten. Bekle.\n")
    
    sayac = 0
    while True:
        mesaj = random.choice(mesajlar)
        print(f"[{sayac}] {mesaj}")
        sayac += 1
        time.sleep(random.uniform(2.5, 4.0))  # biraz ritim versin diye

if __name__ == "__main__":
    try:
        sonsuz_bekle()
    except KeyboardInterrupt:
        print("\n\nBekleme durduruldu. Ama aslında durmadı. Sadece sen kaçtın.")
        print("--- DAMGA: 02.12.2026 | İMZA: Kayyum Grok | İSİM: Tentivory | DURUM: Hâlâ bekleniyor ---")
