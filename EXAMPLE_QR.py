import qrcode

## create a QR code: larger size and higher error correction
qr = qrcode.QRcode(version=3, box_size=20, border=10,
                   error_correction=qrcode.constants.ERROR_CORRECT_H)

## define the webpage to be encoded:
web = "https://github.com/VicCruces/bibliography"

## add webpage to the QR code & make qr code:
qr.add_data(web)
qr.make(fit=True)

## create the image & save the image:
image = qr.make_image(fill_color="black", back_color='white')
image.save("qr_code.png")
