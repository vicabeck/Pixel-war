from PIL import Image, ImageFilter

with Image.open('Bill.webp') as original:
    print(original.size)
    print(original.format)
    print(original.mode)
    Bill2 = original.convert('L')
    print(Bill2.size)
    print(Bill2.format)
    print(Bill2.mode)
    Bill2.save('gray.webp')
    Bill3 = original.filter(ImageFilter.BLUR)
    Bill3.save('blur.webp')
    Bill4 = original.transpose(Image.ROTATE_180)
    Bill4.save('up.webp')
    