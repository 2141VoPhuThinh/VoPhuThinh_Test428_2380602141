from flask import Flask, request, jsonify
from cipher.playfair_cipher import PlayfairCipher
import datetime

app = Flask(__name__)
cipher = PlayfairCipher()

def log_message(action, key, text, result):
    """Hàm in thông báo log ra terminal chuẩn chỉnh"""
    time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n======== [{time_str}] HỆ THỐNG YÊU CẦU ========")
    print(f"Hành động: {action.upper()}")
    print(f"Khóa (Key): {key}")
    print(f"Dữ liệu đầu vào: {text}")
    print(f"Kết quả xử lý:  {result}")
    print("==================================================\n")

@app.route('/api/playfair/encrypt', methods=['POST'])
def encrypt_route():
    data = request.json or {}
    plaintext = data.get('text', '')
    key = data.get('key', '')
    
    ciphertext = cipher.encrypt(plaintext, key)
    
    # In log thông báo ra terminal của Server
    log_message("Mã hóa (Encrypt)", key, plaintext, ciphertext)
    
    return jsonify({
        "status": "success",
        "result": ciphertext
    })

@app.route('/api/playfair/decrypt', methods=['POST'])
def decrypt_route():
    data = request.json or {}
    ciphertext = data.get('text', '')
    key = data.get('key', '')
    
    plaintext = cipher.decrypt(ciphertext, key)
    
    # In log thông báo ra terminal của Server
    log_message("Giải mã (Decrypt)", key, ciphertext, plaintext)
    
    return jsonify({
        "status": "success",
        "result": plaintext
    })

if __name__ == '__main__':
    print("*" * 50)
    print("  SERVER API PLAYFAIR ĐANG CHẠY TRÊN PORT 5000")
    print("  Sẵn sàng nhận request từ Giao diện UI...")
    print("*" * 50)
    app.run(host='127.0.0.1', port=5000, debug=False)