# Yazı Tura

Python ile terminalde oynanan bir tahmin oyunu. Yazı mı tura mı geleceğini tahmin et, istediğin kadar tur oyna ve oyun sonunda kaç kez bildiğini gör.

## Çalıştırma

Oyun Python 3 ile çalışır ve ek paket gerektirmez. Terminali oyunun bulunduğu klasörde açıp işletim sistemine uygun komutu çalıştır.

**Windows**

```powershell
python yazi_tura.py
```

**macOS ve Linux**

```bash
python3 yazi_tura.py
```

## Nasıl oynanır?

1. Adını yaz veya boş bırakıp Enter'a bas.
2. Yazı için **1**, tura için **2** gir. Bilgisayar parayı atar ve sonucu gösterir.
3. Yeni tur için **E**, skorunu görüp çıkmak için **H** gir. Küçük harfler de geçerli.

Geçersiz bir tahmin skoru değiştirmez. Tekrar sorusuna farklı bir cevap verirsen oyun geçerli bir cevap bekler.

## Örnek oyun

```text
Yazı Tura oyununa hoş geldin!
Adın: Deniz
Merhaba, Deniz!

1 - Yazı
2 - Tura
Tahminin: 1
Sonuç: Yazı
Bildin, Deniz!
Tekrar oynamak ister misin? (E/H): e

1 - Yazı
2 - Tura
Tahminin: 2
Sonuç: Yazı
Bilemedin, Deniz.
Tekrar oynamak ister misin? (E/H): h

Oyun bitti!
Doğru tahmin: 1
Yanlış tahmin: 1
```

## Nasıl çalışıyor?

Python'un standart kütüphanesindeki `random` modülü her geçerli tahminde 1 veya 2 üretir. Oyun bu sayıyı metne dönüştürerek klavyeden gelen tahminle karşılaştırır.

İki ayrı sayaç doğru ve yanlış tahminleri tutar. Dış döngü turları yönetir. İç döngü ise tekrar sorusuna geçerli bir cevap gelene kadar aynı soruyu sorar.
