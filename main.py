import os
import time
import keyboard
import pyperclip

KLASOR = os.path.dirname(os.path.abspath(__file__))
DOSYA = os.path.join(KLASOR, "bilmediklerim.txt")

kayitli = set()
if os.path.exists(DOSYA):
    with open(DOSYA, "r", encoding="utf-8") as f:
        kayitli = {s.strip().lower() for s in f if s.strip()}

def kaydet():
    pyperclip.copy("")              # panoyu önce boşalt
    keyboard.send("ctrl+c")         # seçili metni kopyala
    time.sleep(0.15)
    kelime = pyperclip.paste().strip()
    if not kelime:                  # hiçbir şey seçili değilse boş kalır, kaydetmez
        print("  (secili kelime yok)")
        return
    kelime = " ".join(kelime.split())
    if len(kelime) > 100:           # yanlışlıkla koca bir blok seçilirse atla
        print("  (cok uzun, atlandi)")
        return
    if kelime.lower() in kayitli:
        print(f"  zaten var: {kelime}")
        return
    with open(DOSYA, "a", encoding="utf-8") as f:
        f.write(kelime + "\n")
    kayitli.add(kelime.lower())
    print(f"  kaydedildi: {kelime}")

keyboard.add_hotkey("caps lock", kaydet, suppress=True)

print("Hazir.")
print(f"Liste: {DOSYA}")
print("Word'de bir kelime sec -> F4. Cikmak icin Esc.")
keyboard.wait("esc")