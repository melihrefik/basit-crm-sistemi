import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QTabWidget, QMessageBox, QComboBox, QHeaderView, QFrame, QSizePolicy
)
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon
from PyQt5.QtCore import Qt, QSize

# ─────────────────────────── OOP SINIFLAR ───────────────────────────

class Musteri:
    def __init__(self, musteri_id, ad, telefon):
        self.musteri_id = musteri_id
        self.ad = ad
        self.telefon = telefon

class Satis:
    def __init__(self, satis_id, musteri_id, urun, fiyat, durum="Tamamlandi"):
        self.satis_id   = satis_id
        self.musteri_id = musteri_id
        self.urun       = urun
        self.fiyat      = fiyat
        self.durum      = durum

class DestekTalebi:
    def __init__(self, talep_id, musteri_id, aciklama, oncelik="Orta", durum="Acik"):
        self.talep_id   = talep_id
        self.musteri_id = musteri_id
        self.aciklama   = aciklama
        self.oncelik    = oncelik
        self.durum      = durum

# ─────────────────────────── YARDIMCI WIDGET'LAR ───────────────────────────

class KartWidget(QFrame):
    """Golge efektli kart cercevesi."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("kart")
        self.setStyleSheet("""
            QFrame#kart {
                background: #ffffff;
                border: 1px solid #e0e7ef;
                border-radius: 10px;
            }
        """)


class IstatistikKart(QFrame):
    """Ust panelde gosterilen istatistik kutusu."""
    def __init__(self, baslik, deger, renk, ikon_metin, parent=None):
        super().__init__(parent)
        self.setFixedHeight(80)
        self.setObjectName("istat")
        self.setStyleSheet(f"""
            QFrame#istat {{
                background: {renk};
                border-radius: 10px;
            }}
        """)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 10, 16, 10)

        ikon = QLabel(ikon_metin)
        ikon.setFont(QFont("Segoe UI", 22))
        ikon.setStyleSheet("color: rgba(255,255,255,0.85); background: transparent;")

        metin_kutu = QVBoxLayout()
        self.deger_label = QLabel(str(deger))
        self.deger_label.setFont(QFont("Segoe UI", 18, QFont.Bold))
        self.deger_label.setStyleSheet("color: white; background: transparent;")
        baslik_label = QLabel(baslik)
        baslik_label.setFont(QFont("Segoe UI", 9))
        baslik_label.setStyleSheet("color: rgba(255,255,255,0.80); background: transparent;")
        metin_kutu.addWidget(self.deger_label)
        metin_kutu.addWidget(baslik_label)

        layout.addWidget(ikon)
        layout.addLayout(metin_kutu)
        layout.addStretch()

    def guncelle(self, deger):
        self.deger_label.setText(str(deger))


# ─────────────────────────── ANA UYGULAMA ───────────────────────────

class CRMApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.musteriler = []
        self.satislar   = []
        self.talepler   = []
        self._mid = self._sid = self._tid = 0
        self.initUI()

    # ── ID Uretici ──────────────────────────────────────────────────
    def _mid_(self): self._mid += 1; return f"M{self._mid:03d}"
    def _sid_(self): self._sid += 1; return f"S{self._sid:03d}"
    def _tid_(self): self._tid += 1; return f"T{self._tid:03d}"

    # ── Global Stil ─────────────────────────────────────────────────
    def initUI(self):
        self.setWindowTitle("Profesyonel CRM Sistemi")
        self.setMinimumSize(1050, 680)
        self.setStyleSheet("""
            QMainWindow, QWidget { background: #f4f6fb; font-family: 'Segoe UI'; font-size: 13px; }

            /* ── Tab bar ── */
            QTabWidget::pane          { border: none; background: transparent; }
            QTabBar::tab              { background: #dde3f0; color: #5a6a85;
                                        padding: 11px 28px; border-radius: 8px 8px 0 0;
                                        margin-right: 3px; font-size: 13px; }
            QTabBar::tab:selected     { background: #4361ee; color: #ffffff; font-weight: bold; }
            QTabBar::tab:hover        { background: #c5cee8; }

            /* ── Butonlar ── */
            QPushButton               { background: #4361ee; color: white; border: none;
                                        border-radius: 7px; padding: 8px 18px;
                                        font-weight: bold; font-size: 13px; }
            QPushButton:hover         { background: #3451d1; }
            QPushButton:pressed       { background: #2541c4; }
            QPushButton#yesil         { background: #2ec4b6; }
            QPushButton#yesil:hover   { background: #24a99e; }
            QPushButton#kirmizi       { background: #e63946; }
            QPushButton#kirmizi:hover { background: #c1121f; }

            /* ── Girdi alanlari ── */
            QLineEdit, QComboBox      { border: 1.5px solid #d0d8ec; border-radius: 7px;
                                        padding: 7px 10px; background: white;
                                        selection-background-color: #4361ee; }
            QLineEdit:focus, QComboBox:focus { border-color: #4361ee; }

            /* ── Tablo ── */
            QTableWidget              { background: white; border: 1px solid #e0e7ef;
                                        border-radius: 8px; gridline-color: #f0f4ff; }
            QTableWidget::item        { padding: 6px 8px; }
            QTableWidget::item:selected { background: #e8edff; color: #1a1a2e; }
            QHeaderView::section      { background: #4361ee; color: white; font-weight: bold;
                                        padding: 8px; border: none; font-size: 12px; }
            QScrollBar:vertical       { width: 8px; background: #f0f4ff; border-radius: 4px; }
            QScrollBar::handle:vertical { background: #b0bcde; border-radius: 4px; }

            /* ── Diger ── */
            QLabel#baslik             { font-size: 22px; font-weight: bold; color: #1a1a2e; }
            QLabel#altyazi            { font-size: 12px; color: #7a8ba8; }
        """)

        ana = QWidget()
        self.setCentralWidget(ana)
        kok = QVBoxLayout(ana)
        kok.setContentsMargins(20, 16, 20, 16)
        kok.setSpacing(14)

        # ── Baslik ──────────────────────────────────────────────────
        baslik_satir = QHBoxLayout()
        b = QLabel("CRM Sistemi")
        b.setObjectName("baslik")
        ay = QLabel("Musteri | Satis | Destek Yonetimi")
        ay.setObjectName("altyazi")
        v = QVBoxLayout(); v.setSpacing(0)
        v.addWidget(b); v.addWidget(ay)
        baslik_satir.addLayout(v)
        baslik_satir.addStretch()
        kok.addLayout(baslik_satir)

        # ── Istatistik Kartlar ──────────────────────────────────────
        istat_satir = QHBoxLayout()
        istat_satir.setSpacing(12)
        self.k_musteri = IstatistikKart("Toplam Musteri",  0, "#4361ee", "👥")
        self.k_satis   = IstatistikKart("Toplam Satis",    0, "#2ec4b6", "💰")
        self.k_talep   = IstatistikKart("Acik Talepler",   0, "#e63946", "🎧")
        for k in (self.k_musteri, self.k_satis, self.k_talep):
            k.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            istat_satir.addWidget(k)
        kok.addLayout(istat_satir)

        # ── Tab ─────────────────────────────────────────────────────
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        kok.addWidget(self.tabs)

        self.tab_m = QWidget(); self.tabs.addTab(self.tab_m, "  👥  Musteri Yonetimi  ")
        self.tab_s = QWidget(); self.tabs.addTab(self.tab_s, "  💰  Satislar  ")
        self.tab_t = QWidget(); self.tabs.addTab(self.tab_t, "  🎧  Destek Talepleri  ")

        self._musteri_tab_kur()
        self._satis_tab_kur()
        self._talep_tab_kur()

    # ═══════════════════════════════════════════════════════════════
    #  MUSTERI SEKMESI
    # ═══════════════════════════════════════════════════════════════
    def _musteri_tab_kur(self):
        dis = QVBoxLayout(self.tab_m)
        dis.setContentsMargins(0, 12, 0, 0)
        dis.setSpacing(10)

        # Form kart
        kart = KartWidget()
        kart_ic = QHBoxLayout(kart)
        kart_ic.setContentsMargins(16, 12, 16, 12)
        kart_ic.setSpacing(10)

        self.m_ad  = QLineEdit(); self.m_ad.setPlaceholderText("Musteri adi...")
        self.m_tel = QLineEdit(); self.m_tel.setPlaceholderText("Telefon...")
        btn = QPushButton("+ Musteri Ekle")
        btn.setFixedWidth(150)
        btn.clicked.connect(self._musteri_ekle)
        self.m_tel.returnPressed.connect(self._musteri_ekle)

        for w, lbl in ((self.m_ad, "Ad Soyad"), (self.m_tel, "Telefon")):
            col = QVBoxLayout(); col.setSpacing(3)
            l = QLabel(lbl); l.setStyleSheet("color:#7a8ba8; font-size:11px;")
            col.addWidget(l); col.addWidget(w)
            kart_ic.addLayout(col)

        kart_ic.addWidget(btn, alignment=Qt.AlignBottom)
        dis.addWidget(kart)

        # Tablo
        self.m_tablo = self._tablo_olustur(["ID", "Ad Soyad", "Telefon"])
        dis.addWidget(self.m_tablo)

        self.m_durum = QLabel("")
        self.m_durum.setStyleSheet("color:#7a8ba8; font-size:11px;")
        dis.addWidget(self.m_durum)

    def _musteri_ekle(self):
        ad  = self.m_ad.text().strip()
        tel = self.m_tel.text().strip()
        if not ad or not tel:
            QMessageBox.warning(self, "Eksik Alan", "Ad ve telefon zorunludur!"); return
        m = Musteri(self._mid_(), ad, tel)
        self.musteriler.append(m)
        self._musteri_tabloyu_guncelle()
        self._combo_guncelle()
        self.m_ad.clear(); self.m_tel.clear(); self.m_ad.setFocus()
        self.k_musteri.guncelle(len(self.musteriler))

    def _musteri_tabloyu_guncelle(self):
        self.m_tablo.setRowCount(0)
        for r, m in enumerate(self.musteriler):
            self.m_tablo.insertRow(r)
            for c, v in enumerate([m.musteri_id, m.ad, m.telefon]):
                it = QTableWidgetItem(v)
                it.setTextAlignment(Qt.AlignCenter)
                self.m_tablo.setItem(r, c, it)
        self.m_durum.setText(f"Toplam {len(self.musteriler)} musteri kayitli.")

    # ═══════════════════════════════════════════════════════════════
    #  SATIS SEKMESI
    # ═══════════════════════════════════════════════════════════════
    def _satis_tab_kur(self):
        dis = QVBoxLayout(self.tab_s)
        dis.setContentsMargins(0, 12, 0, 0)
        dis.setSpacing(10)

        kart = KartWidget()
        kart_ic = QHBoxLayout(kart)
        kart_ic.setContentsMargins(16, 12, 16, 12)
        kart_ic.setSpacing(10)

        self.s_musteri = QComboBox(); self.s_musteri.setMinimumWidth(180)
        self.s_urun    = QLineEdit(); self.s_urun.setPlaceholderText("Urun / Hizmet...")
        self.s_fiyat   = QLineEdit(); self.s_fiyat.setPlaceholderText("0.00"); self.s_fiyat.setFixedWidth(110)
        self.s_durum_c = QComboBox(); self.s_durum_c.addItems(["Tamamlandi", "Beklemede", "Iptal"]); self.s_durum_c.setFixedWidth(130)
        btn = QPushButton("+ Satis Ekle"); btn.setFixedWidth(130)
        btn.clicked.connect(self._satis_ekle)

        for w, lbl in ((self.s_musteri,"Musteri"), (self.s_urun,"Urun/Hizmet"),
                       (self.s_fiyat,"Fiyat (TL)"), (self.s_durum_c,"Durum")):
            col = QVBoxLayout(); col.setSpacing(3)
            l = QLabel(lbl); l.setStyleSheet("color:#7a8ba8; font-size:11px;")
            col.addWidget(l); col.addWidget(w)
            kart_ic.addLayout(col)
        kart_ic.addWidget(btn, alignment=Qt.AlignBottom)
        dis.addWidget(kart)

        self.s_tablo = self._tablo_olustur(["Satis ID","Musteri","Urun","Fiyat (TL)","Durum"])
        dis.addWidget(self.s_tablo)

        self.s_durum_lbl = QLabel("")
        self.s_durum_lbl.setStyleSheet("color:#7a8ba8; font-size:11px;")
        dis.addWidget(self.s_durum_lbl)

    def _satis_ekle(self):
        if not self.musteriler:
            QMessageBox.warning(self, "Hata", "Once musteri ekleyin!"); return
        urun = self.s_urun.text().strip()
        if not urun:
            QMessageBox.warning(self, "Hata", "Urun adi zorunludur!"); return
        try:
            fiyat = float(self.s_fiyat.text().replace(",","."))
            if fiyat < 0: raise ValueError
        except ValueError:
            QMessageBox.warning(self, "Hata", "Gecerli bir fiyat girin!"); return
        m = self.musteriler[self.s_musteri.currentIndex()]
        s = Satis(self._sid_(), m.musteri_id, urun, fiyat, self.s_durum_c.currentText())
        self.satislar.append(s)
        self._satis_tabloyu_guncelle()
        self.s_urun.clear(); self.s_fiyat.clear()
        self.k_satis.guncelle(len(self.satislar))

    def _satis_tabloyu_guncelle(self):
        self.s_tablo.setRowCount(0)
        toplam = 0
        renk_map = {"Tamamlandi": "#d4edda", "Beklemede": "#fff3cd", "Iptal": "#f8d7da"}
        for r, s in enumerate(self.satislar):
            self.s_tablo.insertRow(r)
            m = next((x for x in self.musteriler if x.musteri_id == s.musteri_id), None)
            degerler = [s.satis_id, m.ad if m else "-", s.urun,
                        f"{s.fiyat:,.2f} TL", s.durum]
            for c, v in enumerate(degerler):
                it = QTableWidgetItem(v)
                it.setTextAlignment(Qt.AlignCenter)
                if c == 4:
                    it.setBackground(QColor(renk_map.get(s.durum, "#ffffff")))
                self.s_tablo.setItem(r, c, it)
            toplam += s.fiyat
        self.s_durum_lbl.setText(f"{len(self.satislar)} satis | Toplam ciro: {toplam:,.2f} TL")

    # ═══════════════════════════════════════════════════════════════
    #  TALEP SEKMESI
    # ═══════════════════════════════════════════════════════════════
    def _talep_tab_kur(self):
        dis = QVBoxLayout(self.tab_t)
        dis.setContentsMargins(0, 12, 0, 0)
        dis.setSpacing(10)

        kart = KartWidget()
        kart_ic = QHBoxLayout(kart)
        kart_ic.setContentsMargins(16, 12, 16, 12)
        kart_ic.setSpacing(10)

        self.t_musteri  = QComboBox(); self.t_musteri.setMinimumWidth(180)
        self.t_aciklama = QLineEdit(); self.t_aciklama.setPlaceholderText("Talep aciklamasi...")
        self.t_oncelik  = QComboBox(); self.t_oncelik.addItems(["Dusuk","Orta","Yuksek"]); self.t_oncelik.setCurrentIndex(1); self.t_oncelik.setFixedWidth(110)
        btn_ekle = QPushButton("+ Talep Ekle"); btn_ekle.setFixedWidth(130)
        btn_ekle.clicked.connect(self._talep_ekle)

        for w, lbl in ((self.t_musteri,"Musteri"), (self.t_aciklama,"Aciklama"), (self.t_oncelik,"Oncelik")):
            col = QVBoxLayout(); col.setSpacing(3)
            l = QLabel(lbl); l.setStyleSheet("color:#7a8ba8; font-size:11px;")
            col.addWidget(l); col.addWidget(w)
            kart_ic.addLayout(col)
        kart_ic.addWidget(btn_ekle, alignment=Qt.AlignBottom)
        dis.addWidget(kart)

        self.t_tablo = self._tablo_olustur(["Talep ID","Musteri","Aciklama","Oncelik","Durum"])
        dis.addWidget(self.t_tablo)

        btn_coz = QPushButton("✔  Secili Talep: Cozuldu")
        btn_coz.setObjectName("yesil"); btn_coz.setFixedWidth(230)
        btn_coz.clicked.connect(self._talep_coz)

        self.t_durum_lbl = QLabel("")
        self.t_durum_lbl.setStyleSheet("color:#7a8ba8; font-size:11px;")

        alt = QHBoxLayout()
        alt.addWidget(btn_coz)
        alt.addStretch()
        alt.addWidget(self.t_durum_lbl)
        dis.addLayout(alt)

    def _talep_ekle(self):
        if not self.musteriler:
            QMessageBox.warning(self, "Hata", "Once musteri ekleyin!"); return
        aciklama = self.t_aciklama.text().strip()
        if not aciklama:
            QMessageBox.warning(self, "Hata", "Aciklama zorunludur!"); return
        m = self.musteriler[self.t_musteri.currentIndex()]
        t = DestekTalebi(self._tid_(), m.musteri_id, aciklama, self.t_oncelik.currentText())
        self.talepler.append(t)
        self._talep_tabloyu_guncelle()
        self.t_aciklama.clear()
        self.k_talep.guncelle(sum(1 for x in self.talepler if x.durum == "Acik"))

    def _talep_coz(self):
        row = self.t_tablo.currentRow()
        if row < 0:
            QMessageBox.information(self, "Bilgi", "Lutfen bir talep secin."); return
        self.talepler[row].durum = "Cozuldu"
        self._talep_tabloyu_guncelle()
        self.k_talep.guncelle(sum(1 for x in self.talepler if x.durum == "Acik"))

    def _talep_tabloyu_guncelle(self):
        self.t_tablo.setRowCount(0)
        oncelik_renk = {"Dusuk":"#d4edda","Orta":"#fff3cd","Yuksek":"#f8d7da"}
        acik = 0
        for r, t in enumerate(self.talepler):
            self.t_tablo.insertRow(r)
            m = next((x for x in self.musteriler if x.musteri_id == t.musteri_id), None)
            degerler = [t.talep_id, m.ad if m else "-", t.aciklama, t.oncelik, t.durum]
            for c, v in enumerate(degerler):
                it = QTableWidgetItem(v)
                it.setTextAlignment(Qt.AlignCenter)
                if c == 3:
                    it.setBackground(QColor(oncelik_renk.get(t.oncelik,"#ffffff")))
                if c == 4:
                    it.setForeground(QColor("#155724") if t.durum == "Cozuldu" else QColor("#721c24"))
                    it.setFont(QFont("Segoe UI", 11, QFont.Bold))
                self.t_tablo.setItem(r, c, it)
            if t.durum == "Acik":
                acik += 1
        self.t_durum_lbl.setText(f"{len(self.talepler)} talep | Acik: {acik} | Cozuldu: {len(self.talepler)-acik}")

    # ═══════════════════════════════════════════════════════════════
    #  ORTAK YARDIMCILAR
    # ═══════════════════════════════════════════════════════════════
    def _tablo_olustur(self, basliklar):
        t = QTableWidget()
        t.setColumnCount(len(basliklar))
        t.setHorizontalHeaderLabels(basliklar)
        t.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        t.setEditTriggers(QTableWidget.NoEditTriggers)
        t.setSelectionBehavior(QTableWidget.SelectRows)
        t.setAlternatingRowColors(True)
        t.setShowGrid(False)
        t.verticalHeader().setVisible(False)
        t.setStyleSheet("alternate-background-color: #f7f9ff;")
        return t

    def _combo_guncelle(self):
        for cb in (self.s_musteri, self.t_musteri):
            cb.clear()
            for m in self.musteriler:
                cb.addItem(f"{m.musteri_id}  {m.ad}")


# ─────────────────────────── GIRIS NOKTASI ───────────────────────────

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 12))
    w = CRMApp()
    w.show()
    sys.exit(app.exec_())