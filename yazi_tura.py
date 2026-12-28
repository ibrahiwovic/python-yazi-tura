"""Terminalde oynanan, doğru ve yanlış tahminleri sayan yazı tura oyunu."""

import random


def oyna():
    print("Yazı Tura oyununa hoş geldin!")
    oyuncu = input("Adın: ").strip() or "Oyuncu"
    print(f"Merhaba, {oyuncu}!")

    # Skorun her turda sıfırlanmaması için sayaçları döngüden önce başlatıyoruz.
    dogru_tahmin = 0
    yanlis_tahmin = 0
    tekrar = "E"

    while tekrar == "E":
        print("\n1 - Yazı")
        print("2 - Tura")
        secim = input("Tahminin: ").strip()

        if secim in ("1", "2"):
            # input() metin döndürdüğü için rastgele sayıyı da metne çeviriyoruz.
            para = str(random.randint(1, 2))
            if para == "1":
                print("Sonuç: Yazı")
            else:
                print("Sonuç: Tura")

            if para == secim:
                dogru_tahmin += 1
                print(f"Bildin, {oyuncu}!")
            else:
                yanlis_tahmin += 1
                print(f"Bilemedin, {oyuncu}.")
        else:
            print("Geçersiz seçim. Yazı için 1, tura için 2 girmelisin.")

        # Geçersiz bir cevap yeni tur başlatmasın veya oyunu bitirmesin.
        tekrar = input("Tekrar oynamak ister misin? (E/H): ").strip().upper()
        while tekrar not in ("E", "H"):
            print("Geçersiz cevap. Lütfen E veya H gir.")
            tekrar = input("Tekrar oynamak ister misin? (E/H): ").strip().upper()

    print("\nOyun bitti!")
    print(f"Doğru tahmin: {dogru_tahmin}")
    print(f"Yanlış tahmin: {yanlis_tahmin}")


if __name__ == "__main__":
    oyna()
