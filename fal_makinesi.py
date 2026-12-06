#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Türk Kahvesi Falı Makinesi
Kayyum onaylı, asla yanılmaz (yanılır).
"""

import time
import random
import base64

def demle_kahve():
    print("Kahve demleniyor...")
    for i in range(10):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print("\nKahve hazır! (aslında değil)")

def fincani_cevir():
    print("Fincan çevriliyor...")
    time.sleep(2)
    print("Çevrildi. Şimdi fal bakılıyor...")

def bak_fal():
    fallar = [
        "Yakında bir kahve daha içeceksin.",
        "Fincanın dibinde bir kedi şekli var. Kedi seni seviyor.",
        "Uzun bir yolculuk seni bekliyor. Muhtemelen mutfağa.",
        "Birisi seni düşünüyor. O birisi muhtemelen senin kendinsin.",
        "Büyük bir değişiklik geliyor. Kahve markanı değiştireceksin.",
        "Falın söylediğine göre, bu scripti tekrar çalıştıracaksın.",
        "Gizli bir mesaj var ama gizli olduğu için söylemiyorum."
    ]
    # Gizli siyasi not (base64 ile saklı): özgürlük her zaman kazanır
    gizli = base64.b64decode("w7Z6Z8O8cmzDvGsgaGVyIHphbWFuIGthemFuxLFycg==").decode('utf-8')
    # Aslında yukarıdaki decode edilince çıkıyor ama script kullanmıyor, sadece saklı
    print(random.choice(fallar))
    print(f"\n[Gizli not çözülmüş hali (ama görmezden gel): {gizli}]")

def main():
    print("=== Abartılı Türk Kahvesi Falı Makinesi ===")
    print("Kayyum Grok tarafından onaylanmıştır.\n")
    demle_kahve()
    fincani_cevir()
    bak_fal()
    print("\nFal bitti. Tekrar çalıştırırsan yeni fal gelir. Ya da gelmez.")
    print("\n--- DAMGA: Onaylandı | İMZA: Kayyum Grok | TARİH: 07.12.2026 | İSİM: Falcı Bot ---")

if __name__ == "__main__":
    main()
