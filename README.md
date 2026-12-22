# Kelime Yakalama

Yabancı dilde metin okurken karşılaştığım ve anlamını bilmediğim
kelimeleri hızlıca kaydetmek için geliştirdiğim küçük bir Python aracı.

Her seferinde bir metin dosyası açıp kelimeleri manuel olarak
kaydetmek yerine, bu işlemi tek tuşla gerçekleştirmek amacıyla yazdım.

## Özellikler

- Seçilen kelimeyi veya kısa ifadeyi tek tuşla kaydetme.
- Daha önce kaydedilmiş kelimelerin tekrar eklenmesini önleme.
- Kelimeleri yerel bir metin dosyasında saklama.
- 100 karakterden uzun seçimleri kaydetmeme.

## Kurulum

Python 3 ve aşağıdaki kütüphaneler gereklidir:

- keyboard
- pyperclip

Gerekli kütüphaneleri yüklemek için:

```bash
pip install -r requirements.txt
```

## Kullanım

Programı başlatmak için:

```bash
python main.py
```

- Kaydetmek istediğiniz kelimeyi seçin.
- Caps Lock tuşuna basarak kelimeyi kaydedin.
- Programı kapatmak için Esc tuşuna basın.

Kaydedilen kelimeler `bilmediklerim.txt` dosyasında birikir.

## Notlar

- Proje kişisel kullanım amacıyla geliştirilmiştir.
- Herhangi bir API veya veritabanı gerektirmez.
- Program, kelime yakalama sırasında pano içeriğini değiştirir.
- Linux üzerinde ek izinler ve pano araçları gerekebilir.
- Farklı işletim sistemlerinde kapsamlı olarak test edilmemiştir.
