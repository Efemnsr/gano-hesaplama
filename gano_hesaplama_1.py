import tkinter as tk
from tkinter import ttk, messagebox
import json, os

# ── Veri ──────────────────────────────────────────────────────────────────────
GRADES = {
    "AA": 4.0, "BA": 3.5, "BB": 3.0, "CB": 2.5,
    "CC": 2.0, "DC": 1.5, "DD": 1.0,
    "FD": 0.5, "FF": 0.0, "NA": 0.0
}
SAVE_FILE = os.path.join(os.path.expanduser("~"), "gano_dersler.json")

BG      = "#0a0e1a"
SURFACE = "#111827"
CARD    = "#1a2235"
BORDER  = "#243050"
ACCENT  = "#3b82f6"
ACCENT2 = "#06b6d4"
GREEN   = "#10b981"
YELLOW  = "#f59e0b"
RED     = "#ef4444"
TEXT    = "#e2e8f0"
MUTED   = "#64748b"

# ── Kayıt ─────────────────────────────────────────────────────────────────────
def load_courses():
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_courses(courses):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)

# ── Ana Uygulama ───────────────────────────────────────────────────────────────
class GANOApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GANO Hesaplayıcı — Mersin Üniversitesi")
        self.root.configure(bg=BG)
        self.root.geometry("820x660")
        self.root.minsize(700, 550)
        self.courses = load_courses()
        self._build_ui()
        self._refresh()

    def _build_ui(self):
        root = self.root

        # ── Başlık ──
        header = tk.Frame(root, bg=BG)
        header.pack(fill="x", padx=30, pady=(24, 0))

        tk.Label(header, text="MERSİN ÜNİVERSİTESİ  ·  BST",
                 bg=BG, fg=ACCENT2, font=("Courier", 9, "bold")).pack(anchor="w")
        tk.Label(header, text="GANO Hesaplayıcı",
                 bg=BG, fg=TEXT, font=("Courier", 22, "bold")).pack(anchor="w", pady=(4,0))
        tk.Label(header, text="Dersleri ekle, notunu gir — GANO otomatik hesaplanır.",
                 bg=BG, fg=MUTED, font=("Helvetica", 10)).pack(anchor="w")

        sep = tk.Frame(root, bg=BORDER, height=1)
        sep.pack(fill="x", padx=30, pady=14)

        # ── GANO Kutusu ──
        gano_frame = tk.Frame(root, bg=CARD, bd=0, highlightbackground=BORDER,
                              highlightthickness=1)
        gano_frame.pack(fill="x", padx=30, pady=(0,14))

        inner = tk.Frame(gano_frame, bg=CARD)
        inner.pack(fill="x", padx=24, pady=18)

        left = tk.Frame(inner, bg=CARD)
        left.pack(side="left", fill="y")

        tk.Label(left, text="GANO", bg=CARD, fg=MUTED,
                 font=("Courier", 9, "bold")).pack(anchor="w")
        self.lbl_gano = tk.Label(left, text="—", bg=CARD, fg=MUTED,
                                  font=("Courier", 52, "bold"))
        self.lbl_gano.pack(anchor="w")
        self.lbl_status = tk.Label(left, text="", bg=CARD, fg=MUTED,
                                    font=("Helvetica", 11, "bold"))
        self.lbl_status.pack(anchor="w")

        right = tk.Frame(inner, bg=CARD)
        right.pack(side="right")

        self._stat_box(right, "Toplam Kredi", "lbl_credits")
        tk.Frame(right, bg=CARD, width=12).pack(side="left")
        self._stat_box(right, "Ders Sayısı",  "lbl_count")

        # ── Ders Ekle ──
        add_outer = tk.Frame(root, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        add_outer.pack(fill="x", padx=30, pady=(0,14))

        add_inner = tk.Frame(add_outer, bg=CARD)
        add_inner.pack(fill="x", padx=20, pady=14)

        tk.Label(add_inner, text="// DERS EKLE", bg=CARD, fg=ACCENT2,
                 font=("Courier", 9, "bold")).grid(row=0, column=0, columnspan=5,
                                                   sticky="w", pady=(0,10))

        for col, txt in enumerate(["Ders Adı", "Kredi", "Harf Notu", "", ""]):
            tk.Label(add_inner, text=txt, bg=CARD, fg=MUTED,
                     font=("Courier", 8)).grid(row=1, column=col, sticky="w", padx=(0,8))

        self.entry_name = tk.Entry(add_inner, bg=SURFACE, fg=TEXT, insertbackground=TEXT,
                                    relief="flat", font=("Helvetica",11),
                                    highlightbackground=BORDER, highlightthickness=1, width=28)
        self.entry_name.grid(row=2, column=0, padx=(0,8), ipady=5)

        self.entry_credit = tk.Entry(add_inner, bg=SURFACE, fg=TEXT, insertbackground=TEXT,
                                      relief="flat", font=("Courier",11),
                                      highlightbackground=BORDER, highlightthickness=1, width=6)
        self.entry_credit.grid(row=2, column=1, padx=(0,8), ipady=5)

        self.grade_var = tk.StringVar(value="CC")
        grade_combo = ttk.Combobox(add_inner, textvariable=self.grade_var,
                                    values=list(GRADES.keys()), width=7,
                                    state="readonly", font=("Courier",11))
        grade_combo.grid(row=2, column=2, padx=(0,12), ipady=3)

        btn_add = tk.Button(add_inner, text="+ EKLE", bg=ACCENT, fg="white",
                             relief="flat", font=("Courier",10,"bold"),
                             cursor="hand2", padx=16, pady=6,
                             command=self._add_course,
                             activebackground="#2563eb", activeforeground="white")
        btn_add.grid(row=2, column=3, padx=(0,8))

        btn_clr = tk.Button(add_inner, text="TÜMÜNÜ SİL", bg=SURFACE, fg=RED,
                             relief="flat", font=("Courier",9),
                             cursor="hand2", padx=10, pady=6,
                             command=self._clear_all,
                             activebackground=CARD, activeforeground=RED)
        btn_clr.grid(row=2, column=4)

        self.entry_name.bind("<Return>", lambda e: self.entry_credit.focus())
        self.entry_credit.bind("<Return>", lambda e: self._add_course())

        # ── Tablo ──
        table_frame = tk.Frame(root, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        table_frame.pack(fill="both", expand=True, padx=30, pady=(0,20))

        tk.Label(table_frame, text="// DERSLERİM", bg=CARD, fg=ACCENT2,
                 font=("Courier",9,"bold")).pack(anchor="w", padx=16, pady=(12,6))

        cols = ("#", "Ders Adı", "Kredi", "Not", "Katsayı", "Puan")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Custom.Treeview",
                        background=SURFACE, foreground=TEXT,
                        fieldbackground=SURFACE, rowheight=32,
                        borderwidth=0, font=("Helvetica",10))
        style.configure("Custom.Treeview.Heading",
                        background=CARD, foreground=MUTED,
                        font=("Courier",8,"bold"), borderwidth=0, relief="flat")
        style.map("Custom.Treeview", background=[("selected", "#1e3a5f")])

        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings",
                                  style="Custom.Treeview")
        widths = [35, 280, 70, 70, 90, 80]
        for col, w in zip(cols, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center" if col != "Ders Adı" else "w")

        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(8,0), pady=(0,8))
        scroll.pack(side="right", fill="y", pady=(0,8), padx=(0,4))

        # Sil butonu (seçili satır)
        tk.Button(root, text="Seçili Dersi Sil (Delete)",
                  bg=SURFACE, fg=RED, relief="flat",
                  font=("Courier",9), cursor="hand2",
                  padx=10, pady=4, command=self._delete_selected,
                  activebackground=CARD).pack(pady=(0,16))

        root.bind("<Delete>", lambda e: self._delete_selected())

    def _stat_box(self, parent, label, attr):
        box = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        box.pack(side="left")
        tk.Label(box, text=label, bg=SURFACE, fg=MUTED,
                 font=("Courier",8)).pack(padx=16, pady=(8,2))
        lbl = tk.Label(box, text="0", bg=SURFACE, fg=TEXT,
                        font=("Courier",20,"bold"))
        lbl.pack(padx=16, pady=(0,8))
        setattr(self, attr, lbl)

    def _add_course(self):
        name   = self.entry_name.get().strip()
        credit = self.entry_credit.get().strip()
        grade  = self.grade_var.get()

        if not name:
            messagebox.showwarning("Eksik Bilgi", "Ders adı gir!", parent=self.root); return
        try:
            credit = int(credit)
            if credit < 1 or credit > 8: raise ValueError
        except:
            messagebox.showwarning("Hatalı Kredi", "1–8 arası kredi gir!", parent=self.root); return

        self.courses.append({"name": name, "credit": credit, "grade": grade})
        save_courses(self.courses)
        self.entry_name.delete(0, "end")
        self.entry_credit.delete(0, "end")
        self.entry_name.focus()
        self._refresh()

    def _delete_selected(self):
        sel = self.tree.selection()
        if not sel: return
        idx = int(self.tree.item(sel[0])["values"][0]) - 1
        del self.courses[idx]
        save_courses(self.courses)
        self._refresh()

    def _clear_all(self):
        if not self.courses: return
        if messagebox.askyesno("Emin misin?", "Tüm dersler silinsin mi?", parent=self.root):
            self.courses = []
            save_courses(self.courses)
            self._refresh()

    def _refresh(self):
        # Tablo
        for row in self.tree.get_children():
            self.tree.delete(row)

        for i, c in enumerate(self.courses, 1):
            pts = GRADES[c["grade"]] * c["credit"]
            self.tree.insert("", "end", values=(
                i, c["name"], c["credit"],
                c["grade"], f"{GRADES[c['grade']]:.1f}", f"{pts:.1f}"
            ))

        self.lbl_count.config(text=str(len(self.courses)))

        # GANO
        if not self.courses:
            self.lbl_gano.config(text="—", fg=MUTED)
            self.lbl_status.config(text="")
            self.lbl_credits.config(text="0")
            return

        total_pts = sum(GRADES[c["grade"]] * c["credit"] for c in self.courses)
        total_crd = sum(c["credit"] for c in self.courses)
        gano = total_pts / total_crd

        # Renk
        if gano >= 3.0:   color = GREEN
        elif gano >= 2.5: color = ACCENT
        elif gano >= 2.0: color = YELLOW
        else:              color = RED

        self.lbl_gano.config(text=f"{gano:.2f}", fg=color)
        self.lbl_credits.config(text=str(total_crd))

        # Durum
        if gano >= 3.5:   status = "🏆 Onur Öğrencisi"
        elif gano >= 3.0: status = "⭐ Yüksek Başarı"
        elif gano >= 2.5: status = "👍 İyi Durum"
        elif gano >= 2.0: status = "⚠️  Koşullu Geçer"
        elif gano >= 1.0: status = "🔴 Riskli Durum"
        else:              status = "‼️  Akademik Risk"

        self.lbl_status.config(text=status, fg=color)


# ── Başlat ────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = GANOApp(root)
    root.mainloop()
