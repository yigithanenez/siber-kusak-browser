# Siber Kuşak Tarayıcı — Chromium Tabanlı Masaüstü Web Tarayıcısı

Python, **PyQt6** ve **Chromium tabanlı `QtWebEngine` (`QWebEngineView`)** motoru kullanılarak geliştirilmiş; koyu temalı, sekmeli ve özel başlangıç sayfalı masaüstü web tarayıcısı.

## Mimari ve Teknoloji

Bu proje, modern web standartlarını (HTML5, CSS3, JavaScript) doğrudan destekleyen **Chromium tabanlı tarayıcı motoru** üzerine kurulmuştur. Arayüz katmanı PyQt6 ile oluşturulmuş, web sayfalarının işlenmesi ise PyQt6'nın Chromium tabanlı `QWebEngineView` bileşeni ve `QTWEBENGINE_CHROMIUM_FLAGS` yapılandırmasıyla sağlanmıştır.

## Özellikler

- **Chromium Tabanlı Web Motoru:** Modern web sitelerini yüksek uyumlulukla açan `QWebEngineView` (Chromium) altyapısı
- **Sekmeli Gezinme:** Aynı anda 10 sekmeye kadar çalışma, sürüklenebilir sekmeler ve yeni sekme bağlantısı (`target="_blank"`) desteği
- **Özel Başlangıç Sayfası (`anasayfa.html`):** Canlı Türkçe saat/tarih, arama kutusu, hızlı erişim kartları ve Python–JavaScript köprüsü (`runJavaScript`) ile yer imlerinin otomatik gösterimi
- **Akıllı Adres Çubuğu:** Yazılan metin URL ise doğrudan siteye gider, değilse DuckDuckGo üzerinden arama yapar
- **Kalıcı Geçmiş ve Yer İmleri:** Ziyaret edilen son 500 site `history.json`, favoriler `bookmarks.json` dosyasında yerel olarak saklanır
- **Klavye Kısayolları:** `F5` (Yenile), `Ctrl+T` (Yeni Sekme), `Ctrl+D` (Yer İmi Ekle)

## Proje Dosya Yapısı

- `main.py` — PyQt6 ana pencere, Chromium tabanlı `QWebEngineView` sekmeleri, koyu tema (QSS), geçmiş ve yer imi yönetimi
- `anasayfa.html` — Özel başlangıç ekranı (HTML5, CSS3, JavaScript)
- `logo.jpg` — Pencere simgesi ve ana sayfa logosu
- `requirements.txt` — Gerekli Python ve Chromium (`PyQt6-WebEngine`) bağımlılıkları

## Kurulum ve Çalıştırma

Bilgisayarınızda **Python 3.10+** kurulu olmalıdır.

1. Depoyu bilgisayarınıza indirin:

```bash
git clone [https://github.com/yigithanenez/siber-kusak-browser.git](https://github.com/yigithanenez/siber-kusak-browser.git)
cd siber-kusak-browser
```

2. Gerekli kütüphaneleri (PyQt6 ve Chromium WebEngine) kurun:

```bash
pip install -r requirements.txt
```

3. Tarayıcıyı başlatın:

```bash
python main.py
```

## Notlar

- `history.json` ve `bookmarks.json` dosyaları uygulamayı ilk kez çalıştırdığınızda otomatik olarak oluşturulur.
- Başlangıç sayfasındaki hızlı erişim bağlantıları `anasayfa.html` içindeki `hizliErisim` dizisinden düzenlenebilir.
