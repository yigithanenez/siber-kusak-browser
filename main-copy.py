import sys
import os
from urllib.parse import quote
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit
from PyQt6.QtCore import QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView

#* Bu dosyanın bulunduğu klasör (yol sabit yazılmaz, her bilgisayarda çalışır)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HOME_URL = QUrl.fromLocalFile(os.path.join(BASE_DIR, "anasayfa.html"))

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setWindowTitle("Browser Siber Kuşak")
        self.setWindowIcon(QIcon(os.path.join(BASE_DIR, "logo.jpg")))
        self.browser = QWebEngineView()
        self.browser.setUrl(HOME_URL)
        self.setCentralWidget(self.browser)
        self.showMaximized()
        
        
        #navbar
        navbar = QToolBar()
        self.addToolBar(navbar)
        
        back_btn = QAction('Geri', self)
        back_btn.triggered.connect(self.browser.back)
        navbar.addAction(back_btn)
        
        forward_btn = QAction('İleri', self)
        forward_btn.triggered.connect(self.browser.forward)
        navbar.addAction(forward_btn)
        
        reload_btn = QAction('Yenile', self)
        reload_btn.triggered.connect(self.browser.reload)
        navbar.addAction(reload_btn)
        
        home_btn = QAction('Ana Sayfa', self)
        home_btn.triggered.connect(self.navigate_home)
        navbar.addAction(home_btn)
        
        self.url_bar = QLineEdit() #? address bar
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)
        
        self.browser.urlChanged.connect(self.update_url)
        
        self.setStyleSheet("""
            QMainWindow, QToolBar {background-color:#0b0f14; border: none; }
            QToolBar { padding: 4px; spacing: 6px; }
            QToolButton { color: #e6edf3; padding: 6px 10px; border-radius: 4px; }
            QToolButton:hover { background-color: #121923; color: #00e676; }
            QLineEdit {
                background-color: #121923; color: #e6edf3;
                border: 1px solid #00e676; border-radius: 6px; padding: 5px 8px;
            }
                           """)
        
    
    def navigate_home(self):
        self.browser.setUrl(HOME_URL)
        
    def navigate_to_url(self):
        text = self.url_bar.text().strip()
        if text.startswith(("http://", "https://")):
            url = text
        elif "." in text and " " not in text:
            url = "https://" + text
        else:
            url = "https://duckduckgo.com/?q=" + quote(text)
        self.browser.setUrl(QUrl(url))
        
    def update_url(self,q):
        self.url_bar.setText(q.toString())
        
app = QApplication(sys.argv)
QApplication.setApplicationName('BrowserSiberKusak')
window = MainWindow()
app.exec()