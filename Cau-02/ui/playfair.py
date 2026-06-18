import sys
import requests
from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QTextEdit, 
                             QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox)
from PyQt5.QtCore import Qt

class PlayfairWidget(QWidget):
    def __init__(self):
        super().__init__()
        # URL gốc của API Server Flask
        self.api_url = "http://127.0.0.1:5000/api/playfair"
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("Playfair Cipher Client UI")
        self.resize(500, 450)
        
        main_layout = QVBoxLayout()
        
        title = QLabel("MÃ HÓA & GIẢI MÃ PLAYFAIR (CLIENT)")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: #2C3E50; margin-bottom: 10px;")
        main_layout.addWidget(title)
        
        # Ô nhập Key
        key_layout = QHBoxLayout()
        key_label = QLabel("Khóa (Key):  ")
        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("Nhập khóa bí mật (Ví dụ: MONARCHY)...")
        key_layout.addWidget(key_label)
        key_layout.addWidget(self.key_input)
        main_layout.addLayout(key_layout)
        
        # Ô nhập Input
        main_layout.addWidget(QLabel("Văn bản gốc (Plaintext / Input):"))
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Nhập văn bản tại đây...")
        main_layout.addWidget(self.input_text)
        
        # Các nút bấm hành động
        btn_layout = QHBoxLayout()
        self.btn_encrypt = QPushButton("Mã Hóa (Gửi API)")
        self.btn_decrypt = QPushButton("Giải Mã (Gửi API)")
        self.btn_clear = QPushButton("Xóa Làm Lại")
        
        self.btn_encrypt.setStyleSheet("background-color: #2ECC71; color: white; padding: 8px; font-weight: bold;")
        self.btn_decrypt.setStyleSheet("background-color: #3498DB; color: white; padding: 8px; font-weight: bold;")
        self.btn_clear.setStyleSheet("background-color: #E74C3C; color: white; padding: 8px;")
        
        btn_layout.addWidget(self.btn_encrypt)
        btn_layout.addWidget(self.btn_decrypt)
        btn_layout.addWidget(self.btn_clear)
        main_layout.addLayout(btn_layout)
        
        # Ô hiển thị kết quả Output
        main_layout.addWidget(QLabel("Kết quả nhận về từ Server:"))
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setStyleSheet("background-color: #ECF0F1; font-weight: bold; color: #272822;")
        main_layout.addWidget(self.output_text)
        
        # Sự kiện nút bấm
        self.btn_encrypt.clicked.connect(self.handle_encrypt)
        self.btn_decrypt.clicked.connect(self.handle_decrypt)
        self.btn_clear.clicked.connect(self.handle_clear)
        
        self.setLayout(main_layout)
        
    def call_api(self, endpoint, text, key):
        """Hàm gửi request POST dạng JSON lên Flask Server"""
        try:
            payload = {"text": text, "key": key}
            response = requests.post(f"{self.api_url}/{endpoint}", json=payload)
            
            if response.status_code == 200:
                res_data = response.json()
                return res_data.get("result", "")
            else:
                QMessageBox.critical(self, "Lỗi Server", f"Server báo lỗi code: {response.status_code}")
                return ""
        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Lỗi kết nối", "Không thể kết nối tới Server API! Bạn đã chạy api.py chưa?")
            return ""

    def handle_encrypt(self):
        key = self.key_input.text().strip()
        text = self.input_text.toPlainText().strip()
        
        if not key or not text:
            QMessageBox.warning(self, "Thiếu thông tin", "Vui lòng nhập đầy đủ Khóa và Văn bản!")
            return
            
        result = self.call_api("encrypt", text, key)
        self.output_text.setText(result)
        
    def handle_decrypt(self):
        key = self.key_input.text().strip()
        text = self.input_text.toPlainText().strip()
        
        if not key or not text:
            QMessageBox.warning(self, "Thiếu thông tin", "Vui lòng nhập đầy đủ Khóa và Văn bản!")
            return
            
        result = self.call_api("decrypt", text, key)
        self.output_text.setText(result)
        
    def handle_clear(self):
        self.key_input.clear()
        self.input_text.clear()
        self.output_text.clear()

if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    window = PlayfairWidget()
    window.show()
    sys.exit(app.exec_())