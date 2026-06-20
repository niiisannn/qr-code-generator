# qr-code-generator

A simple command-line QR code generator written in Python.

## Features

- Generate QR code from any text or URL
- Save as PNG image
- Custom output filename support

## Requirements

```
pip install qrcode[pil]
```

## Usage

```bash
# Generate QR code (default filename: qrcode.png)
python qrgen.py "https://github.com"

# Custom output filename
python qrgen.py "https://github.com" mycode.png

# Encode plain text
python qrgen.py "Hello World"
```

## Example Output

```
========================================
       QR CODE GENERATOR
========================================
  Data    : https://github.com
  Saved   : /home/user/qrcode.png
========================================
```
