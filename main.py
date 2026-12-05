import sys
import os
import tempfile
import json
from datetime import datetime
from urllib.parse import quote
from PyQt6.QtGui import QIcon, QAction, QPixmap, QPainter, QPen, QColor
from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QTabWidget
from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWebEngineWidgets import QWebEngineView

#* Bu dosyanın bulunduğu klasör (yol sabit yazılmaz, her bilgisayarda çalışır)
if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
    DATA_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR = BASE_DIR

HOME_URL = QUrl.fromLocalFile(os.path.join(BASE_DIR, "anasayfa.html"))
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")
BOOKMARK_FILE = os.path.join(DATA_DIR, "bookmarks.json")

def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def make_close_icon(color, name):
    path = os.path.join(tempfile.gettempdir(), name)
    pm = QPixmap(16, 16)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    pen = QPen(QColor(color))
    pen.setWidth(2)
    p.setPen(pen)
    p.drawLine(4, 4, 12, 12)
    p.drawLine(12, 4, 4, 12)
    p.end()
    pm.save(path)
    return path.replace("\\", "/")
        
class WebView(QWebEngineView):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window

    def createWindow(self, window_type):
        return self.main_window.add_tab(QUrl("about:blank"), "Yeni Sekme")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Browser Siber Kuşak")
        self.setWindowIcon(QIcon(os.path.join(BASE_DIR, "logo.jpg")))
        
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.on_tab_changed)
        self.setCentralWidget(self.tabs)
        
        
        #navbar
        navbar = QToolBar()
        self.addToolBar(navbar)
        
        navbar.setMovable(False)

        def make_btn(text, tip, slot, shortcut=None):
            act = QAction(text, self)
            act.setToolTip(tip)
            if shortcut:
                act.setShortcut(shortcut)
            act.triggered.connect(slot)
            navbar.addAction(act)

        make_btn("◀", "Geri", lambda: self.current_browser().back())
        make_btn("▶", "İleri", lambda: self.current_browser().forward())
        make_btn("⟳", "Yenile", lambda: self.current_browser().reload(), "F5")
        make_btn("⌂", "Ana Sayfa", self.navigate_home)
        make_btn("+", "Yeni Sekme (Ctrl+T)", lambda: self.add_tab(), "Ctrl+T")
        make_btn("★", "Yer imi ekle (Ctrl+D)", self.add_bookmark, "Ctrl+D")
        
        self.url_bar = QLineEdit() #? address bar
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)
        
        close_icon = make_close_icon("#8b98a5", "sk_close.png")
        close_hover = make_close_icon("#00e676", "sk_close_hover.png")

        self.tabs.setDocumentMode(True)
        self.tabs.setElideMode(Qt.TextElideMode.ElideRight)
        self.tabs.setMovable(True)

        style = """
            QMainWindow, QToolBar { background-color:#0b0f14; border:none; }
            QToolBar { padding:4px; spacing:6px; }
            QToolButton { color:#e6edf3; font-size:16px; padding:4px 10px; border-radius:4px; }
            QToolButton:hover { background-color:#121923; color:#00e676; }
            QLineEdit {
                background-color:#121923; color:#e6edf3;
                border:1px solid #00e676; border-radius:6px; padding:5px 8px;
            }
            QMenuBar { background-color:#0b0f14; color:#e6edf3; }
            QMenuBar::item:selected { background-color:#121923; color:#00e676; }
            QMenu { background-color:#0b0f14; color:#e6edf3; border:1px solid #00e676; }
            QMenu::item { padding:6px 22px; }
            QMenu::item:selected { background-color:#121923; color:#00e676; }
            QTabWidget::pane { border:none; background:#0b0f14; }
            QTabBar { background:#0b0f14; }
            QTabBar::tab {
                background:#0b0f14; color:#8b98a5;
                padding:8px 14px; min-width:110px; max-width:200px;
                border:none; border-bottom:2px solid transparent;
            }
            QTabBar::tab:hover { background:#121923; color:#e6edf3; }
            QTabBar::tab:selected {
                background:#121923; color:#e6edf3; border-bottom:2px solid #00e676;
            }
            QTabBar::close-button { image:url(CLOSE); padding:2px; border-radius:3px; }
            QTabBar::close-button:hover { image:url(CLOSE_HOVER); background:#1b2635; }
            QToolTip { background-color:#121923; color:#e6edf3; border:1px solid #00e676; }
        """
        self.setStyleSheet(style.replace("CLOSE_HOVER", close_hover).replace("CLOSE", close_icon))
        
        self.history = load_json(HISTORY_FILE)
        self.bookmarks = load_json(BOOKMARK_FILE)
        
        self.history_menu = self.menuBar().addMenu("Geçmiş")
        self.history_menu.aboutToShow.connect(self.fill_history_menu)
        self.bookmark_menu = self.menuBar().addMenu("Yer İmleri")
        self.bookmark_menu.aboutToShow.connect(self.fill_bookmark_menu)
        
        self.add_tab()          # __init__ in son satırı
        self.showMaximized()
        
    def current_browser(self):
        return self.tabs.currentWidget()
        
    def add_tab(self, url=HOME_URL, label="Yeni Sekme"):
        if self.tabs.count() >= 10:
            return
        browser = WebView(self)
        browser.setUrl(url)
        index = self.tabs.addTab(browser, label)
        self.tabs.setCurrentIndex(index)
        # Adres değişince sadece o sekme aktifse adres çubuğunu güncelle
        browser.urlChanged.connect(lambda q, b=browser: self.update_url(q, b))
        # Sayfa başlığı değişince sekme yazısını güncelle
        browser.titleChanged.connect(lambda t, b=browser: self.on_title_changed(t, b))
        
        browser.loadFinished.connect(lambda ok, b=browser: self.record_history(b, ok))
        return browser
    
    def close_tab(self, index):
        if self.tabs.count() > 1:
            widget = self.tabs.widget(index)
            self.tabs.removeTab(index)
            widget.deleteLater()
        else:
            self.close() #son sekme kapanırsa pencere kapanır
            
        
    def on_tab_changed(self, index):
        b = self.current_browser()
        if b:
            self.url_bar.setText(b.url().toString())
            self.set_window_title(b.title())        
    
    def navigate_home(self):
        self.current_browser().setUrl(HOME_URL)
        
    def navigate_to_url(self):
        text = self.url_bar.text().strip()
        if text.startswith(("http://", "https://")):
            url = text
        elif "." in text and " " not in text:
            url = "https://" + text
        else:
            url = "https://duckduckgo.com/?q=" + quote(text)
        self.current_browser().setUrl(QUrl(url))

    def update_url(self,q, browser=None):
        if browser == self.current_browser():
            self.url_bar.setText(q.toString())
            
            
    def set_window_title(self, title):
        self.setWindowTitle(f"{title} — Siber Kuşak" if title else "Siber Kuşak")

    def on_title_changed(self, title, browser):
        idx = self.tabs.indexOf(browser)
        self.tabs.setTabText(idx, title or "Yeni Sekme")
        self.tabs.setTabToolTip(idx, title)
        if browser == self.current_browser():
            self.set_window_title(title)
            
    def record_history(self, browser, ok):
        if not ok:
            return
        url = browser.url().toString()
        if url.startswith("file:"):
            if url.endswith("anasayfa.html"):
                js = f"yerImleriniEkle({json.dumps(self.bookmarks, ensure_ascii=False)})"
                browser.page().runJavaScript(js)
            return
        if self.history and self.history[-1]["url"] == url:
            return
        self.history.append({
            "title": browser.title() or url,
            "url": url,
            "time": datetime.now().strftime("%d.%m.%Y %H:%M"),
        })
        self.history = self.history[-500:]
        save_json(HISTORY_FILE, self.history)
        
    def fill_history_menu(self):
        self.history_menu.clear()
        for item in reversed(self.history[-20:]):
            act = QAction(item["title"][:50], self)
            act.triggered.connect(lambda checked=False, u=item["url"]: self.add_tab(QUrl(u)))
            self.history_menu.addAction(act)
        if self.history:
            self.history_menu.addSeparator()
            self.history_menu.addAction("Geçmişi temizle", self.clear_history)
        else:
            self.history_menu.addAction("(boş)").setEnabled(False)

    def clear_history(self):
        self.history = []
        save_json(HISTORY_FILE, self.history)

    def add_bookmark(self):
        b = self.current_browser()
        url = b.url().toString()
        if url.startswith("file:") or any(x["url"] == url for x in self.bookmarks):
            return
        self.bookmarks.append({"title": b.title() or url, "url": url})
        save_json(BOOKMARK_FILE, self.bookmarks)

    def fill_bookmark_menu(self):
        self.bookmark_menu.clear()
        for item in self.bookmarks:
            act = QAction(item["title"][:50], self)
            act.triggered.connect(lambda checked=False, u=item["url"]: self.add_tab(QUrl(u)))
            self.bookmark_menu.addAction(act)
        if self.bookmarks:
            self.bookmark_menu.addSeparator()
            self.bookmark_menu.addAction("Yer imlerini temizle", self.clear_bookmarks)
        else:
            self.bookmark_menu.addAction("(boş)").setEnabled(False)

    def clear_bookmarks(self):
        self.bookmarks = []
        save_json(BOOKMARK_FILE, self.bookmarks)
            
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--disable-gpu --disable-logging"
        
app = QApplication(sys.argv)
QApplication.setApplicationName('BrowserSiberKusak')
window = MainWindow()
app.exec()