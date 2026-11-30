# IPv4 hálózatelemző

## Hallgató
Bartha Lajos Attila

## Feladat leírása
Grafikus Python-program IPv4-címek és alhálózatok elemzésére. A felhasználó IP-címet és prefixet ad meg. A program megjeleníti a hálózati címet, maszkot, broadcast címet, használható címtartományt, címszámot és címtípust. Az eredmény szövegfájlba menthető. A /31 és /32 prefixeket különleges esetként kezeli.

## Indítás
Python 3.10 vagy újabb ajánlott. Külső csomag nem szükséges; a tkinter legyen telepítve.

```bash
python main.py
```

## Modulok és függvények
- os : getcwd()
- ipaddress (bemutatandó modul): ip_address(), ip_interface(), ip_network()
- tkinter: Tk(), StringVar(); a ttk, filedialog és messagebox almodulok grafikus elemei és párbeszédablakai (asksaveasfilename(), showerror(), showwarning(), showinfo())
- halozat_BLA (saját modul): halozat_elemzes_BLA()
- Beépített fájlkezelés: open(), write()

## Osztály
HalozatApp_BLA: __init__(), elemzes(), mentes(), torles(). A grafikus felület és az eseménykezelés megvalósítása.

## Eseménykezelés
Gombnyomás és Enter billentyű. A root az alapablak, az app a saját osztály példánya.