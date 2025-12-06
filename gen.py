import qrcode

def generate_qr(data, filename):
    # Create a QR Code object with customization
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    qr.add_data(data)
    qr.make(fit=True)

    # Create an image from the QR Code instance
    img = qr.make_image(fill_color="black", back_color="white")
    
    img.save(filename)
    print(f"Success! QR code saved as '{filename}'")

if __name__ == "__main__":
    print("--- QR Code Generator ---")
    link = input("Enter text or URL: ")
    name = input("Enter filename (e.g., my_code.png): ")
    
    if not name.endswith(".png"):
        name += ".png"
        
    generate_qr(link, name)
