Clipboard History Logger
========================

Hallgató: Gadácsi László - SG1LFJ

Feladat leírása
---------------
Asztali vágólapkezelő alkalmazás Pythonban. A program másodpercenként figyeli a rendszer vágólapját, és táblázatban listázza a kimásolt szövegeket a másolás idejével. A hosszú vagy többsoros szövegek egy sorba tördelve, rövidítve jelennek meg, de dupla kattintással vagy a Copy selected gombbal az eredeti, teljes szöveg másolható vissza. Az előzmények törölhetők és CSV fájlba menthetők.

Modulok és függvények
---------------------
 
Saját modul (gl_clipboard.py):
- add_to_history() - szöveg és időbélyeg mentése a listába
- remove_from_history() - elem törlése index alapján
- get_new_clipboard_text() - új vágólap-tartalom ellenőrzése
- clear_history() - teljes előzménylista ürítése

Bemutatandó modul (pyperclip):
- pyperclip.paste() - vágólap tartalmának kiolvasása
- pyperclip.copy() - szöveg másolása a vágólapra
- pyperclip.is_available() - vágólap-kezelő elérhetőségének ellenőrzése

Tanult modulok:
- tkinter - grafikus felület (Tk, Label, Frame, ttk.Treeview, ttk.Scrollbar, ttk.Button, filedialog.asksaveasfilename, after, mainloop)
- csv - CSV fájl írása (csv.writer, writerow)
- datetime - időbélyeg kezelése (datetime.now, strftime)

Saját függvények (main.py):
- gl_remove_item() - kijelölt sor törlése
- gl_update_clipboard_history() - vágólap periodikus frissítése és táblázatba írása
- gl_copy_item() - kijelölt szöveg visszamásolása a vágólapra
- gl_clear_history() - összes elem törlése
- gl_update_count() - tárolt elemek darabszámának frissítése
- gl_export_csv() - előzmények mentése CSV fájlba

Osztályok
---------
- GLClipboard (gl_clipboard.py) - a vágólap figyeléséért és a naplózott adatok tárolásáért felelős osztály.

Indítás
-------
Külső függőség telepítése és a program futtatása:

pip install pyperclip
python main.py