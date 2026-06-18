import re

class PlayfairCipher:
    def __init__(self):
        pass

    def _prepare_key(self, key):
        # Chuyển thành chữ hoa, thay J bằng I, lọc bỏ ký tự không phải chữ cái
        key = key.upper().replace('J', 'I')
        key = re.sub(r'[^A-Z]', '', key)
        
        # Tạo chuỗi ma trận không trùng lặp
        matrix_string = ""
        for char in key:
            if char not in matrix_string:
                matrix_string += char
                
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ" # Không có J
        for char in alphabet:
            if char not in matrix_string:
                matrix_string += char
                
        # Chuyển thành ma trận 5x5
        matrix = [list(matrix_string[i:i+5]) for i in range(0, 25, 5)]
        return matrix

    def _find_position(self, matrix, char):
        for r in range(5):
            for c in range(5):
                if matrix[r][c] == char:
                    return r, c
        return None

    def _prepare_text(self, text, encrypt=True):
        text = text.upper().replace('J', 'I')
        text = re.sub(r'[^A-Z]', '', text)
        
        if not encrypt:
            return text
            
        prepared = ""
        i = 0
        while i < len(text):
            char1 = text[i]
            char2 = text[i+1] if (i + 1) < len(text) else 'X'
            
            if char1 == char2:
                prepared += char1 + 'X'
                i += 1
            else:
                prepared += char1 + char2
                i += 2
                
        if len(prepared) % 2 != 0:
            prepared += 'X'
            
        return prepared

    def encrypt(self, plaintext, key):
        if not key or not plaintext:
            return ""
        matrix = self._prepare_key(key)
        text = self._prepare_text(plaintext, encrypt=True)
        ciphertext = ""
        
        for i in range(0, len(text), 2):
            r1, c1 = self._find_position(matrix, text[i])
            r2, c2 = self._find_position(matrix, text[i+1])
            
            if r1 == r2: # Cùng hàng
                ciphertext += matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5]
            elif c1 == c2: # Cùng cột
                ciphertext += matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2]
            else: # Khác hàng khác cột (Hình chữ nhật)
                ciphertext += matrix[r1][c2] + matrix[r2][c1]
                
        return ciphertext

    def decrypt(self, ciphertext, key):
        if not key or not ciphertext:
            return ""
        matrix = self._prepare_key(key)
        text = self._prepare_text(ciphertext, encrypt=False)
        plaintext = ""
        
        for i in range(0, len(text), 2):
            r1, c1 = self._find_position(matrix, text[i])
            r2, c2 = self._find_position(matrix, text[i+1])
            
            if r1 == r2:
                plaintext += matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5]
            elif c1 == c2:
                plaintext += matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2]
            else:
                plaintext += matrix[r1][c2] + matrix[r2][c1]
                
        return plaintext