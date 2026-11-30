import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
from halozat_BLA import halozat_elemzes_BLA


class HalozatApp_BLA:
    def __init__(self, root):
        self.eredmeny = ""
        root.title("IPv4 hálózatelemző - BLA")
        root.resizable(False, False)

        keret = ttk.Frame(root, padding=20)
        keret.grid(row=0, column=0)

        ttk.Label(keret, text="IPv4 hálózatelemző", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=3, pady=10)
        ttk.Label(keret, text="IPv4-cím:").grid(row=1, column=0, sticky="w", pady=5)
        self.ip = ttk.Entry(keret, width=35)
        self.ip.grid(row=1, column=1, columnspan=2, sticky="ew")
        self.ip.insert(0, "192.168.10.70")

        ttk.Label(keret, text="Prefix (0–32):").grid(row=2, column=0, sticky="w", pady=5)
        self.prefix = ttk.Entry(keret)
        self.prefix.grid(row=2, column=1, columnspan=2, sticky="ew")
        self.prefix.insert(0, "26")

        ttk.Button(keret, text="Elemzés", command=self.elemzes_BLA).grid(row=3, column=0, sticky="ew", pady=10)
        ttk.Button(keret, text="Véletlen példa", command=self.pelda_BLA).grid(row=3, column=1, columnspan=2, sticky="ew", padx=5)

        self.kijelzo = ttk.Label(keret, text="Az eredmény itt jelenik meg.", justify="left", width=54)
        self.kijelzo.grid(row=4, column=0, columnspan=3, sticky="nw", pady=10)

        ttk.Button(keret, text="Mentés", command=self.mentes_BLA).grid(row=5, column=0, sticky="ew", pady=5)
        ttk.Button(keret, text="Törlés", command=self.torles_BLA).grid(row=5, column=1, sticky="ew", padx=5)
        ttk.Button(keret, text="Kilépés", command=root.destroy).grid(row=5, column=2, sticky="ew")

        root.bind("<Return>", self.elemzes_BLA)
        self.ip.focus_set()

    def elemzes_BLA(self, event=None):
        try:
            self.eredmeny = halozat_elemzes_BLA(self.ip.get().strip(), self.prefix.get().strip())
            self.kijelzo.config(text=self.eredmeny)
        except ValueError:
            self.eredmeny = ""
            self.kijelzo.config(text="Érvénytelen bemenet.")
            messagebox.showerror("Hiba", "Adj meg helyes IPv4-címet és 0–32 közötti egész prefixet!")

    def torles_BLA(self):
        self.ip.delete(0, tk.END)
        self.prefix.delete(0, tk.END)
        self.eredmeny = ""
        self.kijelzo.config(text="Az eredmény itt jelenik meg.")
        self.ip.focus_set()

    def pelda_BLA(self):
        self.torles_BLA()
        cim = f"192.168.{random.randint(0, 255)}.{random.randint(1, 254)}"
        self.ip.insert(0, cim)
        self.prefix.insert(0, "24")
        self.elemzes_BLA()

    def mentes_BLA(self):
        if self.eredmeny == "":
            messagebox.showwarning("Figyelem", "Először elemezz egy hálózatot!")
            return

        utvonal = filedialog.asksaveasfilename(initialfile="halozat.txt", defaultextension=".txt", filetypes=[("Szövegfájl", "*.txt")])
        if utvonal:
            try:
                with open(utvonal, "w", encoding="utf-8") as fajl:
                    fajl.write(self.eredmeny)
                messagebox.showinfo("Mentés", "Az eredmény mentve.")
            except OSError:
                messagebox.showerror("Hiba", "A fájl nem menthető!")


if __name__ == "__main__":
    root = tk.Tk()
    app = HalozatApp_BLA(root)
    root.mainloop()
