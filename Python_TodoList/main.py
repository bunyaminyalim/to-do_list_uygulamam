import tkinter as tk
from tkinter import messagebox
import json
import os

DOSYA_ADI = "yapilacaklar_gui.json"

class TodoApp:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Python Görev Yöneticisi")
        self.pencere.geometry("400x450")

        # Verileri Yükle
        self.gorevler = self.verileri_yukle()

        # Arayüz Elemanları
        self.label = tk.Label(pencere, text="Yapılacaklar Listesi", font=("Arial", 14, "bold"))
        self.label.pack(pady=10)

        self.giris_alani = tk.Entry(pencere, font=("Arial", 12), width=30)
        self.giris_alani.pack(pady=5)

        self.ekle_butonu = tk.Button(pencere, text="Görev Ekle", command=self.gorev_ekle, bg="#4CAF50", fg="white")
        self.ekle_butonu.pack(pady=5)

        self.liste_kutusu = tk.Listbox(pencere, font=("Arial", 12), width=40, height=10)
        self.liste_kutusu.pack(pady=10, padx=20)

        self.sil_butonu = tk.Button(pencere, text="Seçiliyi Sil", command=self.gorev_sil, bg="#f44336", fg="white")
        self.sil_butonu.pack(pady=5)

        # Listeyi ilk açılışta doldur
        self.listeyi_guncelle()

    def verileri_yukle(self):
        if os.path.exists(DOSYA_ADI):
            try:
                with open(DOSYA_ADI, "r", encoding="utf-8") as f:
                    return json.load(f)
            except: return []
        return []

    def verileri_kaydet(self):
        with open(DOSYA_ADI, "w", encoding="utf-8") as f:
            json.dump(self.gorevler, f, ensure_ascii=False, indent=4)

    def listeyi_guncelle(self):
        self.liste_kutusu.delete(0, tk.END)
        for gorev in self.gorevler:
            self.liste_kutusu.insert(tk.END, gorev)

    def gorev_ekle(self):
        yeni_gorev = self.giris_alani.get().strip()
        if yeni_gorev:
            self.gorevler.append(yeni_gorev)
            self.verileri_kaydet()
            self.listeyi_guncelle()
            self.giris_alani.delete(0, tk.END)
        else:
            messagebox.showwarning("Uyarı", "Boş görev ekleyemezsiniz!")

    def gorev_sil(self):
        try:
            secili_indeks = self.liste_kutusu.curselection()[0]
            self.gorevler.pop(secili_indeks)
            self.verileri_kaydet()
            self.listeyi_guncelle()
        except IndexError:
            messagebox.showwarning("Uyarı", "Lütfen silmek için bir görev seçin!")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()