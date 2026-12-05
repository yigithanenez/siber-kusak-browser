# Siber Kuşak Tarayıcı

Python ve PyQt6 (Chromium tabanlı `QWebEngineView`) kullanılarak geliştirilmiş, koyu temalı ve özel başlangıç sayfalı masaüstü web tarayıcısı.

## Özellikler

- **Sekmeli Gezinme:** Aynı anda 10 sekmeye kadar çalışma, sürüklenebilir sekmeler ve yeni sekme bağlantısı (`target="_blank"`) desteği
- **Özel Başlangıç Sayfası (`anasayfa.html`):** Canlı Türkçe saat/tarih, arama kutusu, hızlı erişim kartları ve kaydedilen yer imlerinin otomatik gösterimi
- **Akıllı Adres Çubuğu:** Yazılan metin URL ise doğrudan siteye gider, değilse DuckDuckGo üzerinden arama yapar
- **Kalıcı Geçmiş ve Yer İmleri:** Ziyaret edilen son 500 site `history.json`, favoriler `bookmarks.json` dosyasında yerel olarak saklanır
- **Kısayollar:** `F5` (Yenile), `Ctrl+T` (Yeni Sekme), `Ctrl+D` (Yer İmi Ekle)

## Proje Dosya Yapısı

- `main.py` — PyQt6 ana pencere, sekmeler, koyu tema (QSS), geçmiş ve yer imi yönetimi
- `anasayfa.html` — Özel başlangıç ekranı (HTML5, CSS3, JavaScript)
- `logo.jpg` — Pencere simgesi ve ana sayfa logosu
- `requirements.txt` — Gerekli Python bağımlılıkları

## Kurulum ve Çalıştırma

Bilgisayarınızda **Python 3.10+** kurulu olmalıdır.

1. Depoyu bilgisayarınıza indirin:
   ```bash
   git clone [https://github.com/yigithanenez/siber-kusak-browser.git](https://github.com/yigithanenez/siber-kusak-browser.git)
   cd siber-kusak-browser

2. Gerekli kütüphaneleri kurun: pip install -r requirements.txt

3. Tarayıcıyı başlatın: python main.py


NOTLAR: 
- history.json ve bookmarks.json dosyaları uygulamayı ilk kez çalıştırdığınızda otomatik olarak oluşturulur.
- Başlangıç sayfasındaki hızlı erişim bağlantıları anasayfa.html içindeki hizliErisim dizisinden düzenlenebilir.
