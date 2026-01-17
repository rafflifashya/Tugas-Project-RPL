import qrcode
import os 

try:
    data = input('Enter the text or URL: ').strip()
    filename = input('Enter the filename (contoh: myqr): ').strip()

 
    if not filename.endswith('.png'):
        filename += '.png'

    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

  
    image = qr.make_image(fill_color='black', back_color='white')
    image.save(filename)

    print(f'✅ QR code berhasil disimpan sebagai: {filename}')

 
    os.startfile(filename) if os.name == 'nt' else os.system(f'open {filename}')

except Exception as e:
    print(f'❌ Terjadi kesalahan: {e}')