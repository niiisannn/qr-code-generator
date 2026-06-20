import qrcode
import sys
import os

def generate_qr(data, filename="qrcode.png"):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

    print("\n" + "=" * 40)
    print("       QR CODE GENERATOR")
    print("=" * 40)
    print(f"  Data    : {data}")
    print(f"  Saved   : {os.path.abspath(filename)}")
    print("=" * 40 + "\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python qrgen.py <text_or_url> [output_filename]")
        print('Example: python qrgen.py "https://github.com" mycode.png')
        sys.exit(1)

    data = sys.argv[1]
    filename = sys.argv[2] if len(sys.argv) > 2 else "qrcode.png"

    generate_qr(data, filename)
