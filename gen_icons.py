from PIL import Image, ImageDraw

def draw_bear(size):
    img = Image.new('RGBA', (size, size), (255, 248, 240, 255))
    draw = ImageDraw.Draw(img)
    cx, cy = size/2, size/2
    s = size / 512.0

    # Fur shadow around body
    draw.ellipse([cx - 115*s, cy + 18*s, cx + 115*s, cy + 248*s], fill=(200, 168, 130, 50))

    # Body
    draw.ellipse([cx - 105*s, cy + 25*s, cx + 105*s, cy + 255*s], fill=(200, 168, 130, 255))

    # Belly
    draw.ellipse([cx - 59*s, cy + 65*s, cx + 59*s, cy + 189*s], fill=(245, 237, 228, 255))

    # Ears
    for ex in [cx - 50*s, cx + 50*s]:
        draw.ellipse([ex - 23*s, cy - 72*s, ex + 23*s, cy - 26*s], fill=(160, 132, 92, 255))
        draw.ellipse([ex - 12*s, cy - 60*s, ex + 12*s, cy - 36*s], fill=(224, 192, 168, 255))

    # Paws
    for px in [cx - 75*s, cx + 75*s]:
        draw.ellipse([px - 17*s, cy + 200*s, px + 17*s, cy + 228*s], fill=(160, 132, 92, 255))

    # Head
    draw.ellipse([cx - 72*s, cy - 78*s, cx + 72*s, cy + 66*s], fill=(200, 168, 130, 255))

    # Eyes
    for ex in [cx - 23*s, cx + 23*s]:
        draw.ellipse([ex - 8*s, cy - 18*s, ex + 8*s, cy + 8*s], fill=(44, 24, 16, 255))
        draw.ellipse([ex - 5*s, cy - 14*s, ex + 1*s, cy - 8*s], fill=(255, 255, 255, 255))

    # Nose
    draw.ellipse([cx - 10*s, cy + 2*s, cx + 10*s, cy + 16*s], fill=(61, 43, 31, 255))

    # Mouth
    draw.arc([cx - 14*s, cy + 10*s, cx + 14*s, cy + 34*s], start=20, end=160, fill=(61, 43, 31, 255), width=max(2, int(2.5*s)))

    return img

draw_bear(512).save('D:/my-vscode/gulu/icon-512.png')
draw_bear(192).save('D:/my-vscode/gulu/icon-192.png')
print('Done: icon-512.png and icon-192.png generated')
