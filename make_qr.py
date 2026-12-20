import qrcode 
github_link = 'https://github.com/salasjuliana33-a11y'

qr = qrcode.QRCode(version = None, box_size= 10, border= 4)

#version = none and fit=True will allow the library to pick the smallest version that fits
# box_size is how many pixels wide each little sqaure is. 
# border control how many boxes thick the border should be. 

qr.add_data(github_link)
qr.make(fit=True)

img = qr.make_image(fill_color = 'black', back_color = 'white')
# fill color will be balck, back color will set the background white
img.save('github_qr.png')