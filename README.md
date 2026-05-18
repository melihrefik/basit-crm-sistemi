🗂️ Profesyonel CRM Sistemi

Müşteri, satış ve destek talebi yönetimini tek pencerede bir araya getiren masaüstü CRM uygulaması.


📖 Proje Hakkında
Profesyonel CRM Sistemi, PyQt5 ile geliştirilmiş sade ve işlevsel bir masaüstü müşteri ilişkileri yönetim uygulamasıdır. Küçük ve orta ölçekli işletmelerin müşterilerini, satışlarını ve destek taleplerini kolayca takip edebilmesi için tasarlanmıştır.

🚀 Özellikler

👥 Müşteri Yönetimi — Müşteri ekleme, listeleme ve otomatik ID atama
💰 Satış Takibi — Ürün/hizmet bazlı satış kaydı, durum renk kodlaması ve toplam ciro hesaplama
🎧 Destek Talepleri — Öncelik seviyeli (Düşük / Orta / Yüksek) talep oluşturma ve tek tıkla çözüme alma
📊 Canlı İstatistik Kartları — Toplam müşteri, satış sayısı ve açık talep bilgisi anlık güncelleme
🎨 Modern Arayüz — Sekme tabanlı navigasyon, renkli durum etiketleri ve kart bileşenleri
✅ Form Doğrulama — Eksik veya hatalı girişlerde kullanıcı dostu uyarı mesajları


🖥️ Arayüz
Sekmeİçerik👥 Müşteri YönetimiAd, telefon girişi ve müşteri listesi tablosu💰 SatışlarMüşteri seçimi, ürün/fiyat/durum girişi ve renkli satış tablosu🎧 Destek TalepleriÖncelikli talep oluşturma, tablo ve "Çözüldü" işaretleme

🛠️ Kullanılan Teknolojiler
TeknolojiKullanım AmacıPython 3.xTemel programlama diliPyQt5Masaüstü GUI framework'üQTabWidgetSekmeli navigasyon yapısıQTableWidgetVeri listeleme ve tablo görünümüQComboBox / QLineEditForm girdi bileşenleri

⚙️ Kurulum
Gereksinimler

Python 3.7+
pip

Adımlar
bash# 1. Repoyu klonla
git clone https://github.com/kullanici-adin/crm-sistemi.git
cd crm-sistemi

# 2. Bağımlılığı yükle
pip install PyQt5

# 3. Uygulamayı başlat
python basit_crm_sistemi.py

📁 Proje Yapısı
crm-sistemi/
│
├── basit_crm_sistemi.py    # Tek dosya uygulama
│
│   ├── Musteri             # Müşteri veri modeli
│   ├── Satis               # Satış veri modeli
│   ├── DestekTalebi        # Destek talebi veri modeli
│   ├── KartWidget          # Gölge efektli kart bileşeni
│   ├── IstatistikKart      # Üst panel istatistik kutusu
│   └── CRMApp              # Ana uygulama penceresi
│
└── README.md

🏗️ Mimari
Uygulama OOP prensiplerine uygun olarak üç katmanlı bir yapıda tasarlanmıştır:
CRMApp (QMainWindow)
│
├── Başlık + İstatistik Kartları
│   ├── k_musteri  →  Toplam Müşteri sayısı
│   ├── k_satis    →  Toplam Satış sayısı
│   └── k_talep    →  Açık Talep sayısı
│
└── QTabWidget
    ├── Tab 0: Müşteri Yönetimi
    │   └── Form Kartı + QTableWidget
    ├── Tab 1: Satışlar
    │   └── Form Kartı + Renkli QTableWidget + Ciro özeti
    └── Tab 2: Destek Talepleri
        └── Form Kartı + Öncelik renkli tablo + "Çözüldü" butonu

🎨 Durum Renk Kodlaması
Satışlar
DurumRenk✅ TamamlandıYeşil⏳ BeklemedeSarı❌ İptalKırmızı
Destek Talepleri — Öncelik
ÖncelikRenk🟢 DüşükYeşil🟡 OrtaSarı🔴 YüksekKırmızı
