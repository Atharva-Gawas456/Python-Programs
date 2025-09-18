import qrcode # type: ignore

qr = qrcode.make('https://www.hotstar.com/in/home')
qr.save("qrcode.pdf")
print("QR code generated successfully")
