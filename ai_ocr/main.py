import pytesseract
from PIL import Image
import io
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/ocr', methods=['POST'])
def process_ocr():
    if 'image' not in request.files:
        return jsonify({"error": "Tidak ada file gambar yang dikirim"}), 400
        
    img_bytes = request.files['image'].read()
    
    # Konversi bytes gambar agar bisa dibaca Tesseract OCR
    img = Image.open(io.BytesIO(img_bytes))
    
    # Proses pembacaan teks otomatis
    text_result = pytesseract.image_to_string(img)
    
    # Bersihkan spasi/enter yang tidak penting
    clean_text = " ".join(text_result.split())
    
    return jsonify({"text": clean_text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
