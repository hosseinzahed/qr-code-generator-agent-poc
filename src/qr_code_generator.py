import qrcode
import base64
from io import BytesIO
import json

# List of data to embed in QR codes - this will be replaced by main.py
data_list = ["PLACEHOLDER_DATA"]

results = []

for data in data_list:
    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Generate the image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert image to base64
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    
    results.append({
        "data": data,
        "base64": img_base64
    })

print(json.dumps(results))
