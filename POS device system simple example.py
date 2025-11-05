import tkinter as tk
from tkinter import messagebox, scrolledtext
from datetime import datetime

urunler = {
    "101": ["Ekmek", 15.00],
    "102": ["Süt", 10.00],
    "103": ["Yumurta", 20.00],
    "104": ["Türk Kahvesi", 100],
}

sepet = []

root = tk.Tk()
root.title("POS Cihazı Sistemi")
root.geometry("600x500")
root.configure(bg="#f0f0f0")

baslik = tk.Label(root, text="POS CİHAZI SİSTEMİ", font=("Arial", 16, "bold"), bg="#2c3e50", fg="white", pady=10)
baslik.pack(fill=tk.X)

output_frame = tk.Frame(root, bg="#f0f0f0")
output_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

output_text = scrolledtext.ScrolledText(output_frame, font=("Courier", 10), bg="white", height=20)
output_text.pack(fill=tk.BOTH, expand=True)


def yazdir(metin):
    """Çıktı alanına metin yazdır"""
    output_text.insert(tk.END, metin + "\n")
    output_text.see(tk.END)


def temizle():
    """Çıktı alanını temizle"""
    output_text.delete(1.0, tk.END)



def urun_listesi():
    temizle()
    yazdir("Ürün Listesi".center(60))
    yazdir(f'{"Kod":<10}{"Ürün Adı":<20}{"Fiyat":>15}')
    yazdir("*" * 60)
    for kod in sorted(urunler.keys()):
        ad = urunler[kod][0]
        fiyat = urunler[kod][1]
        yazdir(f"{kod:<10}{ad:<10}{fiyat:>14.2f} TL")


def urun_ekle():
    def ekle():
        kod = kod_entry.get().strip()
        if kod in urunler:
            try:
                adet = int(adet_entry.get())
                if adet <= 0:
                    messagebox.showwarning("Uyarı", "Adet sıfırdan büyük olmalıdır!")
                    return

                sepet.append({
                    "kod": kod,
                    "ad": urunler[kod][0],
                    "adet": adet,
                    "fiyat": urunler[kod][1],
                    "toplam": urunler[kod][1] * adet
                })

                messagebox.showinfo("Başarılı", f'{adet} adet {urunler[kod][0]} sepete eklendi')
                ekle_pencere.destroy()

            except ValueError:
                messagebox.showerror("Hata", "Geçersiz adet!")
        else:
            messagebox.showerror("Hata", f'{kod} Ürün Bulunamadı!')

    ekle_pencere = tk.Toplevel(root)
    ekle_pencere.title("Ürün Ekle")
    ekle_pencere.geometry("300x150")
    ekle_pencere.configure(bg="white")
    ekle_pencere.transient(root)
    ekle_pencere.grab_set()

    tk.Label(ekle_pencere, text="Ürün Kodu:", bg="white", font=("Arial", 10)).pack(pady=10)
    kod_entry = tk.Entry(ekle_pencere, font=("Arial", 10))
    kod_entry.pack(pady=5)

    tk.Label(ekle_pencere, text="Adet:", bg="white", font=("Arial", 10)).pack(pady=10)
    adet_entry = tk.Entry(ekle_pencere, font=("Arial", 10))
    adet_entry.pack(pady=5)

    tk.Button(ekle_pencere, text="Ekle", command=ekle, bg="#27ae60", fg="white", font=("Arial", 10, "bold")).pack(
        pady=10)


def sepeti_goster():
    temizle()
    if not sepet:
        yazdir("Sepet Boş")
    else:
        yazdir("Sepet".center(60))
        yazdir(f"{'Ürün':<30}{'Fiyat':>12}{'Adet':>8} {'Toplam':>15}")
        yazdir("*" * 60)
        genel_toplam = 0
        for urun in sepet:
            yazdir(f"{urun['ad']:<25} {urun['fiyat']:>11.2f} {urun['adet']:>8} {urun['toplam']:>15.2f} TL")
            genel_toplam += urun['toplam']
        yazdir(f"{'GENEL TOPLAM:':>56} {genel_toplam:>14.2f} TL")


def odeme_al():
    if not sepet:
        messagebox.showwarning("Uyarı", "Sepetiniz Boş! Önce Ürün Ekleyiniz")
        return

    genel_toplam = 0
    for urun in sepet:
        genel_toplam += urun["toplam"]

    def onayla():
        try:
            odenen = float(odenen_entry.get())
            if odenen < genel_toplam:
                messagebox.showerror("Hata",
                                     f'Yetersiz Bakiye: {genel_toplam:.2f} TL\nÖdeme Farkı: {genel_toplam - odenen:.2f} TL')
            else:
                para_ustu = odenen - genel_toplam
                odeme_pencere.destroy()

                # Fiş yazdır
                temizle()
                yazdir("*" * 60)
                yazdir("---Fiş Yazdır---")
                yazdir(f'Tarih: {datetime.now().strftime("%Y/%m/%d %H:%M:%S")}')
                yazdir("*" * 60)
                yazdir(f"{'Ürün':<25} {'Fiyat':>12}{'Adet':>8} {'Toplam':>15}")
                yazdir("*" * 60)

                for urun in sepet:
                    yazdir(f"{urun['ad']:<25} {urun['fiyat']:>11.2f} TL {urun['adet']:>6} {urun['toplam']:>9.2f} TL")

                yazdir("*" * 60)
                yazdir(f"{'Toplam:':>46} {genel_toplam:>13.2f} TL")
                yazdir(f"{'Ödenen:':>46} {odenen:>13.2f} TL")
                yazdir(f"{'Para Üstü:':>46} {para_ustu:>13.2f} TL")
                yazdir("*" * 60)
                yazdir("Teşekkür Ederiz".center(60))
                yazdir("*" * 60)

                sepet.clear()
                messagebox.showinfo("Başarılı", "İşlem Tamamlandı! Sepet Temizlendi")

        except ValueError:
            messagebox.showerror("Hata", "Geçersiz Tutar!")

    odeme_pencere = tk.Toplevel(root)
    odeme_pencere.title("Ödeme Al")
    odeme_pencere.geometry("300x150")
    odeme_pencere.configure(bg="white")
    odeme_pencere.transient(root)
    odeme_pencere.grab_set()

    tk.Label(odeme_pencere, text=f"Ödenecek Tutar: {genel_toplam:.2f} TL", bg="white", font=("Arial", 12, "bold")).pack(
        pady=20)

    tk.Label(odeme_pencere, text="Ödenen Tutar:", bg="white", font=("Arial", 10)).pack(pady=5)
    odenen_entry = tk.Entry(odeme_pencere, font=("Arial", 10))
    odenen_entry.pack(pady=5)
    odenen_entry.focus()

    tk.Button(odeme_pencere, text="Onayla", command=onayla, bg="#3498db", fg="white", font=("Arial", 10, "bold")).pack(
        pady=10)


def sepeti_temizle():
    if not sepet:
        messagebox.showinfo("Bilgi", "Sepet Zaten Boş!")
    else:
        cevap = messagebox.askyesno("Onay", "Sepeti temizlemek istediğinize emin misiniz?")
        if cevap:
            sepet.clear()
            messagebox.showinfo("Başarılı", "Sepet Temizlendi!")


def cikis():
    cevap = messagebox.askyesno("Çıkış", "Sistemden çıkmak istediğinize emin misiniz?")
    if cevap:
        messagebox.showinfo("Hoşçakalın", "Sistemden Çıkılıyor... Tekrar Bekleriz!")
        root.destroy()



buton_frame = tk.Frame(root, bg="#f0f0f0")
buton_frame.pack(fill=tk.X, padx=10, pady=10)

tk.Button(buton_frame, text="1. Ürün Listesi", command=urun_listesi, bg="#3498db", fg="white",
          font=("Arial", 10, "bold"), width=20).grid(row=0, column=0, padx=5, pady=5)
tk.Button(buton_frame, text="2. Ürün Ekle", command=urun_ekle, bg="#27ae60", fg="white", font=("Arial", 10, "bold"),
          width=20).grid(row=0, column=1, padx=5, pady=5)
tk.Button(buton_frame, text="3. Sepeti Göster", command=sepeti_goster, bg="#f39c12", fg="white",
          font=("Arial", 10, "bold"), width=20).grid(row=1, column=0, padx=5, pady=5)
tk.Button(buton_frame, text="4. Ödeme Al/Fiş", command=odeme_al, bg="#9b59b6", fg="white", font=("Arial", 10, "bold"),
          width=20).grid(row=1, column=1, padx=5, pady=5)
tk.Button(buton_frame, text="5. Sepeti Temizle", command=sepeti_temizle, bg="#e67e22", fg="white",
          font=("Arial", 10, "bold"), width=20).grid(row=2, column=0, padx=5, pady=5)
tk.Button(buton_frame, text="0. Çıkış", command=cikis, bg="#e74c3c", fg="white", font=("Arial", 10, "bold"),
          width=20).grid(row=2, column=1, padx=5, pady=5)

yazdir("=== POS Cihazı Sistemi'ne Hoşgeldiniz ===")
yazdir("Lütfen bir işlem seçiniz...\n")

root.mainloop()


